import itertools

import networkx as nx

from common import *


class WLHash(Reel):
    """Real Weisfeiler-Lehman colour refinement on three small molecules."""

    def construct(self):
        # heavy atoms only: propan-1-ol twice (renumbered, redrawn), and methoxyethane
        A = (["C", "C", "C", "O"], [(0, 1), (1, 2), (2, 3)])
        B = (["O", "C", "C", "C"], [(0, 2), (2, 1), (1, 3)])
        C = (["C", "C", "O", "C"], [(0, 1), (1, 2), (2, 3)])
        shapes = [
            [(-1.5, -.35), (-.5, .35), (.5, -.35), (1.5, .35)],
            [(-1.05, .75), (.85, .1), (-.15, .1), (.85, -.85)],
            [(-1.5, -.35), (-.5, .35), (.5, -.35), (1.5, .35)],
        ]
        xs = [-4.4, 0, 4.4]
        heads = [("Answer key (ground truth)", TEAL), ("Model’s answer 1", TEXT), ("Model’s answer 2", TEXT)]

        def graph(m):
            g = nx.Graph()
            for i, s in enumerate(m[0]):
                g.add_node(i, el=s)
            g.add_edges_from(m[1])
            return g

        gs = [graph(m) for m in (A, B, C)]
        hashes = [nx.weisfeiler_lehman_graph_hash(g, node_attr="el", iterations=2)[:6] for g in gs]
        assert hashes[0] == hashes[1] != hashes[2]

        # colour refinement, labels shared across the three molecules
        rounds = [[dict(g.nodes(data="el")) for g in gs]]
        for _ in range(1):
            prev = rounds[-1]
            rounds.append([{v: (p[v], tuple(sorted(p[u] for u in g[v]))) for v in g}
                           for g, p in zip(gs, prev)])
        pal = [TEAL, ROSE, GOLD, VIOLET, GREEN, RUST, SLATE, "#B5609C"]
        seen, colour = [], {}
        for r in rounds:
            for lab in r:
                for v in lab.values():
                    if v not in colour:
                        colour[v] = pal[len(seen)]
                        seen.append(v)

        mols, atoms, bonds, nums = VGroup(), [], [], []
        side = [(-.5, 0), (.5, .1), (0, .53), (.5, 0)]   # where answer 1 has room for its numbers
        for k, m in enumerate((A, B, C)):
            at = [atom(s, [xs[k] + x, 1.0 + y, 0], SLATE, r=0.34) for s, (x, y) in zip(m[0], shapes[k])]
            bd = VGroup(*[bond(at[i], at[j]) for i, j in m[1]])
            nu = VGroup(*[M(str(i + 1), 21, SLATE).move_to(a.get_center() + np.array([*(side[i] if k == 1 else (0, .53)), 0]))
                          for i, a in enumerate(at)])
            atoms.append(at); bonds.append(bd); nums.append(nu)
            mols.add(VGroup(bd, *at, nu))
        hd = VGroup(*[on_line(t, x, 2.42, 26, c, FONT, True) for (t, c), x in zip(heads, xs)])
        self.play(LaggedStart(*[FadeIn(VGroup(h, m), shift=UP * 0.2) for h, m in zip(hd, mols)], lag_ratio=0.3))
        cap = MT("All three are C<sub>3</sub>H<sub>8</sub>O. Which answer has the same constitution?", 30).move_to(DOWN * 3.05)
        self.play(FadeIn(cap))
        self.cue()

        def recap(old, s, col=TEXT):
            new = T(s, 30, col).move_to(DOWN * 3.05)
            self.play(FadeOut(old), FadeIn(new), run_time=0.6)
            return new

        def bars(r):
            out = VGroup()
            for k, lab in enumerate(rounds[r]):
                order = sorted(lab.values(), key=seen.index)
                out.add(VGroup(*[Square(0.42, stroke_width=0, fill_opacity=1, fill_color=colour[l])
                                 for l in order]).arrange(RIGHT, buff=0.06).move_to([xs[k], -0.75, 0]))
            return out

        def paint(r):
            return [atoms[k][i][0].animate.set_fill(interpolate_color(ManimColor(PANEL), ManimColor(colour[l]), 0.5), 1).set_stroke(colour[l])
                    for k, lab in enumerate(rounds[r]) for i, l in lab.items()]

        cap = recap(cap, "Round 0: label each atom by its element")
        self.play(*[FadeOut(n) for n in nums], *paint(0))
        bar = bars(0)
        self.play(LaggedStart(*[FadeIn(b, shift=DOWN * 0.25) for b in bar], lag_ratio=0.2))
        tie = T("isomers: identical at this stage", 26, SLATE).move_to([0, -1.5, 0])
        self.play(FadeIn(tie))
        self.cue()

        cap = recap(cap, "Round 1: each atom adds the labels of its neighbours")
        msgs = VGroup()
        anims = []
        for k, g in enumerate(gs):
            for u, v in g.edges:
                for s, t in ((u, v), (v, u)):
                    d = Dot(atoms[k][s].get_center(), radius=0.09,
                            color=colour[rounds[0][k][s]]).set_z_index(3)
                    msgs.add(d)
                    anims.append(d.animate.move_to(atoms[k][t].get_center()))
        self.play(FadeIn(msgs), FadeOut(tie), run_time=0.4)
        self.play(*anims, run_time=1.4)
        self.play(FadeOut(msgs), *paint(1), run_time=0.9)
        nbar = bars(1)
        self.play(*[ReplacementTransform(a, b) for a, b in zip(bar, nbar)])
        self.cue()

        hs = VGroup(*[M(h, 34, c).move_to([x, -1.45, 0])
                      for h, x, c in zip(hashes, xs, (TEAL, TEAL, RUST))])
        self.play(LaggedStart(*[TransformFromCopy(b, h) for b, h in zip(nbar, hs)], lag_ratio=0.2))
        v1 = T("same hash, then confirmed", 26, TEAL).move_to([0, -2.02, 0])
        v2 = T("different hash: check 2", 26, RUST).move_to([4.4, -2.02, 0])
        self.play(FadeIn(v1), FadeIn(v2))
        names = VGroup(*[T(n, 26, SLATE).move_to([x, -2.45, 0]) for n, x in
                         zip(("propan-1-ol", "propan-1-ol", "methoxyethane"), xs)])
        self.play(FadeIn(names))
        cap = recap(cap, "WL hash: a short code for a structure, a bit like an InChIKey")
        self.cue()


def formula(s, size=26, color=TEXT):
    return MT(s, size, color)


class NetworkAlign(Reel):
    """Step 2: which species corresponds to which? Ester hydrolysis, annotated and extracted."""

    ESTER, HO, TI = "RCO<sub>2</sub>R'", "HO<sup>–</sup>", "tetrahedral"
    ACID, RO, CARB, ROH = "RCO<sub>2</sub>H", "R'O<sup>–</sup>", "RCO<sub>2</sub><sup>–</sup>", "R'OH"
    # the seven species of each side, in drawing order; the answer lost the charge of the carboxylate (M_07)
    KEY = [ESTER, HO, TI, ACID, RO, CARB, ROH]
    ANS = [HO, ESTER, RO, TI, ACID, ROH, ACID]
    # steps as (reactants, products): addition, collapse, proton transfer
    KEY_STEPS = [({0, 1}, {2}), ({2}, {3, 4}), ({3, 4}, {5, 6})]
    ANS_STEPS = [({0, 1}, {3}), ({3}, {4, 2}), ({4, 2}, {6, 5})]

    @classmethod
    def verdicts(cls, X):
        """The three checks and the cost of the thesis (methods chapter, evaluation pipeline).
        Returns which check decided each pair, the verdicts S, the context fit 1 - D, and the best assignment."""
        def g(f):
            G = nx.Graph()
            for i, (el, _, _, ch) in enumerate(X[f][0]):
                G.add_node(i, a=f"{el}{ch}")
            for a, b, o in X[f][1]:
                G.add_edge(a, b, o=str(o))
            return G
        code = lambda G: nx.weisfeiler_lehman_graph_hash(G, node_attr="a", edge_attr="o")
        K, A = [g(f) for f in cls.KEY], [g(f) for f in cls.ANS]
        n = len(K)
        by, S, I = np.zeros((n, n), int), np.zeros((n, n), int), np.zeros((n, n), int)
        for i in range(n):
            for j in range(n):
                if code(K[i]) == code(A[j]):
                    by[i, j], S[i, j], I[i, j] = 1, 1, 1
                elif abs(len(K[i]) - len(A[j])) > 1:   # one atom apart is left to the judge
                    by[i, j] = 2
                else:           # stands in for the LLM judge: only a charge differs, so forgive it
                    by[i, j] = 3
                    bare = lambda f: ([a[0] for a in X[f][0]], X[f][1])
                    S[i, j] = bare(cls.KEY[i]) == bare(cls.ANS[j])

        def partners(steps):
            G = [set() for _ in range(n)]
            for R, P in steps:
                for m in R:
                    G[m] |= {("co-reactant", o) for o in R - {m}} | {("to", o) for o in P}
                for m in P:
                    G[m] |= {("co-product", o) for o in P - {m}} | {("from", o) for o in R}
            return G
        gk, ga = partners(cls.KEY_STEPS), partners(cls.ANS_STEPS)
        fit = np.zeros((n, n))
        for i in range(n):
            for j in range(n):
                h = sum(any(q == r and S[o, u] for q, u in ga[j]) for r, o in gk[i])
                h += sum(any(q == r and S[o, u] for q, o in gk[i]) for r, u in ga[j])
                fit[i, j] = h / (len(gk[i]) + len(ga[j]))
        wc = 1000 * (n + 1)
        C = -wc * (n + 1) * S + wc * np.round(1 - fit, 3) - I
        best = min(itertools.permutations(range(n)), key=lambda q: sum(C[i, q[i]] for i in range(n)))
        return by, S, fit, best

    def construct(self):
        # species as atom-and-bond graphs: (atoms: element, x, y, charge), (bonds: i, j, order)
        X = {
            self.ESTER: ([("R", -.44, -.10, 0), ("C", -.15, .04, 0), ("O", -.15, .36, 0), ("O", .14, -.12, 0), ("R'", .43, .04, 0)],
                         [(0, 1, 1), (1, 2, 2), (1, 3, 1), (3, 4, 1)]),
            self.HO: ([("O", 0, 0, -1)], []),
            self.TI: ([("R", -.33, 0, 0), ("C", 0, 0, 0), ("O", 0, .33, -1), ("O", .33, 0, 0), ("O", 0, -.33, 0), ("R'", .31, -.33, 0)],
                      [(0, 1, 1), (1, 2, 1), (1, 3, 1), (1, 4, 1), (4, 5, 1)]),
            self.ACID: ([("R", -.32, -.14, 0), ("C", 0, 0, 0), ("O", 0, .33, 0), ("O", .32, -.14, 0)], [(0, 1, 1), (1, 2, 2), (1, 3, 1)]),
            self.CARB: ([("R", -.32, -.14, 0), ("C", 0, 0, 0), ("O", 0, .33, 0), ("O", .32, -.14, -1)], [(0, 1, 1), (1, 2, 2), (1, 3, 1)]),
            self.RO: ([("R'", -.17, 0, 0), ("O", .17, 0, -1)], [(0, 1, 1)]),
            self.ROH: ([("R'", -.17, 0, 0), ("O", .17, 0, 0)], [(0, 1, 1)]),
        }
        ink = {"R": TEAL, "R'": GOLD, "C": TEXT, "O": "#C8402F"}
        rad = 0.55

        def species(f, pos, col=SLATE):
            """ring + drawn graph; [0] is the ring"""
            at, bd = X[f]
            g = VGroup()
            for i, j, o in bd:
                p, q = np.array([*at[i][1:3], 0]), np.array([*at[j][1:3], 0])
                n = rotate_vector((q - p) / np.linalg.norm(q - p), PI / 2) * 0.035
                for d in ((n, -n) if o == 2 else (0 * n,)):
                    g.add(Line(p + d, q + d, color=TEXT, stroke_width=3.5))
            for el, x, y, c in at:
                g.add(Dot([x, y, 0], radius=0.115, color=ink[el]))
                if c:
                    g.add(minus(ink[el], 0.13).move_to([x + 0.17, y + 0.15, 0]))
            ring = Circle(rad, color=col, stroke_width=3.5, fill_color=BG, fill_opacity=1)
            whole = VGroup(ring, g.scale(0.87, about_point=ORIGIN)).move_to([*pos, 0]).set_z_index(2)
            g.set_z_index(3)      # stays visible while the ring changes colour
            return whole

        xs, hi, lo = [-5.6, -4.1, -2.6, -1.1], 0.92, -1.0
        left = [(self.ESTER, (xs[0], hi)), (self.HO, (xs[0], lo)), (self.TI, (xs[1], 0)), (self.ACID, (xs[2], hi)),
                (self.RO, (xs[2], lo)), (self.CARB, (xs[3], hi)), (self.ROH, (xs[3], lo))]
        # the same network, laid out the other way round and numbered differently
        right = [(self.HO, (-xs[0], hi)), (self.ESTER, (-xs[0], lo)), (self.RO, (-xs[2], hi)), (self.TI, (-xs[1], 0)),
                 (self.ACID, (-xs[2], lo)), (self.ROH, (-xs[3], hi)), (self.ACID, (-xs[3], lo))]
        partner = [1, 0, 3, 4, 2, 6, 5]          # index in right for each entry of left
        by, S, fit, best = self.verdicts(X)
        assert [f for f, _ in left] == self.KEY and [f for f, _ in right] == self.ANS and list(best) == partner
        L = [species(s, p) for s, p in left]
        Rr = [species(s, p) for s, p in right]
        name = lambda f: formula(f, 22) if f != self.TI else T("tetrahedral", 21)
        fl = VGroup(*[name(s).move_to([p[0], p[1] - 0.80, 0]) for s, p in left])
        fr = VGroup(*[name(s).move_to([p[0], p[1] - 0.80, 0]) for s, p in right])
        nl = VGroup(*[M(f"M_0{i + 1}", 20, SLATE).move_to([p[0], p[1] + 0.73, 0]) for i, (_, p) in enumerate(left)])
        nr = VGroup(*[M(f"M_0{i + 1}", 20, SLATE).move_to([p[0], p[1] + 0.73, 0]) for i, (_, p) in enumerate(right)])

        def arrow(a, b):
            u = b - a
            u = u / np.linalg.norm(u)
            return Arrow(a + u * (rad + 0.05), b - u * (rad + 0.05), buff=0, color=SLATE, stroke_width=4, tip_length=0.16,
                         max_tip_length_to_length_ratio=0.8, max_stroke_width_to_length_ratio=99)

        def edges(nodes, pairs):
            return VGroup(*[arrow(nodes[i].get_center(), nodes[j].get_center()) for i, j in pairs])

        el = edges(L, ((0, 2), (1, 2), (2, 3), (2, 4), (3, 5), (4, 6)))
        ER = ((1, 3), (0, 3), (3, 4), (3, 2), (4, 6), (2, 5))
        er = edges(Rr, ER)
        hl = on_line("Answer key (ground truth)", -3.35, 2.4, 26, TEAL, FONT, True)
        hr = on_line("Model’s answer (extraction)", 3.35, 2.4, 26, ROSE, FONT, True)
        cards = VGroup(*[RoundedRectangle(corner_radius=0.22, width=6.1, height=4.05, stroke_width=0, fill_color=PANEL, fill_opacity=1)
                         .move_to([x, 0.0, 0]).set_z_index(-2) for x in (-3.35, 3.35)])
        legend = VGroup(*[VGroup(Dot(radius=0.115, color=ink[e]), T(e, 25)).arrange(RIGHT, buff=0.12) for e in ("R", "C", "O", "R'")])
        legend.arrange(RIGHT, buff=0.55).move_to([0, -2.4, 0])
        low = DOWN * 3.05
        cap = T("Ester hydrolysis: each node is a molecule, each arrow a step", 30).move_to(low)
        self.play(FadeIn(hl, cards[0], el, nl, fl, *L), run_time=1.0)
        self.play(FadeIn(hr, cards[1], er, nr, fr, legend, *Rr), run_time=1.0)
        self.play(FadeIn(cap), run_time=0.6)
        self.cue()

        def recap(old, t, col=TEXT, sub=None):
            """new caption; sub: the technical name, small, below the plain words"""
            new = VGroup(T(t, 30, col).move_to(low))
            if sub:
                new.add(T(sub, 24, SLATE).move_to(low + DOWN * 0.48))
            self.play(FadeOut(old), FadeIn(new), run_time=0.6)
            return new

        both = [L[0], Rr[0]]
        self.play(*[c[0].animate.set_stroke(RUST, 8) for c in both],
                  *[n[0].animate.set_color(RUST).scale(1.4) for n in (nl, nr)], run_time=1.0)
        cap = recap(cap, "Labels do not help: M_01 is not the same species", RUST)
        self.cue()

        # zoom in on three species that are easy to confuse
        pickL, pickR = [3, 5, 6], [4, 6, 5]
        self.play(*[c[0].animate.set_stroke(SLATE, 3.5) for c in both],
                  *[n[0].animate.set_color(SLATE).scale(1 / 1.4) for n in (nl, nr)], run_time=0.5)
        cl = [L[i].copy() for i in pickL]
        cr = [Rr[i].copy() for i in pickR]
        fcl = [fl[i].copy() for i in pickL]
        fcr = [fr[i].copy() for i in pickR]
        ids = [nr[i].copy() for i in pickR]        # M_05, M_07, M_06
        # everything else fades, and the three species fly out of the networks into the comparison
        rest = VGroup(el, er, nl, *[x for i, x in enumerate(nr) if i not in pickR], *[x for i in range(7) if i not in pickL for x in (L[i], fl[i])],
                      *[x for i in range(7) if i not in pickR for x in (Rr[i], fr[i])])
        ys = [1.2, -0.15, -1.5]
        h2 = VGroup(on_line("answer key", -4.7, 2.12, 26, TEAL, FONT, True), on_line("model", -1.9, 2.12, 26, ROSE, FONT, True))
        self.remove(*[x[i] for x in (L, fl) for i in pickL], *[x[i] for x in (Rr, fr, nr) for i in pickR])
        self.add(*cl, *cr, *fcl, *fcr, *ids)
        self.play(FadeOut(hl, hr, legend, cards, rest),
                  *[c.animate.move_to([x, y, 0], aligned_edge=e)
                    for g, x, e in ((cl, -4.7, ORIGIN), (cr, -1.9, ORIGIN), (fcl, -5.4, RIGHT), (fcr, -1.2, LEFT))
                    for c, y in zip(g, ys)],
                  *[c.animate.move_to([-1.2, y - 0.36, 0], aligned_edge=LEFT) for c, y in zip(ids, ys)], FadeIn(h2), run_time=1.4)
        s, x0, y0 = 1.2, 2.55, 1.0
        ctr = lambda i, j: np.array([x0 + j * 1.55, y0 - i * s, 0])
        cells = [[RoundedRectangle(corner_radius=0.06, width=1.45, height=1.1, stroke_width=0, fill_color=PANEL, fill_opacity=1)
                  .move_to(ctr(i, j)) for j in range(3)] for i in range(3)]
        rh = VGroup(*[formula(f, 24, TEAL).move_to([x0 - 1.35, y0 - i * s, 0]) for i, f in enumerate((self.ACID, self.CARB, self.ROH))])
        ch = VGroup(*[M(f"M_0{j + 1}", 22, ROSE).move_to([x0 + k * 1.55, y0 + 0.85, 0]) for k, j in enumerate(pickR)])
        flat = [c for row in cells for c in row]
        cap = recap(cap, "Each pair stops at the first check that can decide it")
        self.play(FadeIn(*flat, rh, ch), run_time=0.6)
        words = {}

        def check(k, col):
            """fill in the pairs that check k decides"""
            an = []
            for a, i in enumerate(pickL):
                for b, j in enumerate(pickR):
                    if by[i, j] == k:
                        yes = bool(S[i, j])
                        words[a, b] = T("same" if yes else "different", 24, TEXT if yes else SLATE).move_to(ctr(a, b))
                        an.append(AnimationGroup(cells[a][b].animate.set_fill(col, 0.32 if yes else 0.12), FadeIn(words[a, b])))
            self.play(LaggedStart(*an, lag_ratio=0.25), run_time=1.3)

        cap = recap(cap, "Check 1: is it the same structure?", TEAL, "WL hash, then an exact graph comparison")
        check(1, TEAL)
        self.cue()
        cap = recap(cap, "Check 2: is the size clearly different?", TEXT, "more than one heavy atom apart")
        check(2, SLATE)
        self.cue()
        cap = recap(cap, "Check 3: still unclear? Ask an LLM", GOLD, "LLM judge: the same, with a lost charge")
        check(3, GOLD)
        self.cue()

        # two candidates each for the acid and the carboxylate: reaction partners decide
        cap = recap(cap, "Two candidates each. Whose reaction partners fit?")
        two = [(a, b) for a in range(2) for b in range(2)]
        assert all(S[pickL[a], pickR[b]] for a, b in two)
        fits = {(a, b): T(f"{100 * fit[pickL[a], pickR[b]]:.0f}% fit", 23, TEXT).move_to(ctr(a, b) + DOWN * 0.24) for a, b in [*two, (2, 2)]}
        self.play(*[words[k].animate.shift(UP * 0.2) for k in fits], *[FadeIn(f) for f in fits.values()], run_time=0.9)
        cap = recap(cap, "Choose the best overall pairs", TEAL, "Hungarian algorithm: one partner each")
        lines = VGroup()
        for a in range(3):
            b = pickR.index(best[pickL[a]])
            ln = Line(cl[a].get_center(), cr[b].get_center(), color=TEAL, stroke_width=8).set_z_index(1)
            lines.add(ln)
            self.play(Create(ln), cells[a][b].animate.set_fill(TEAL, 0.45).set_stroke(TEAL, 5), run_time=0.6)
        self.cue()

        # both networks again; partners light up in place, pair by pair
        pal = [TEAL, ROSE, GOLD, VIOLET, SLATE, GREEN, RUST]
        self.play(FadeOut(lines, h2, rh, ch, *cl, *cr, *fcl, *fcr, *ids, *flat, *words.values(), *fits.values()), run_time=0.5)
        self.play(FadeIn(hl, hr, cards, el, er, fl, fr, *L, *Rr), run_time=0.8)
        cap = recap(cap, "Partners found: same colour, same species")

        def lit(c, col):
            return c[0].animate.set_stroke(col, 8).set_fill(interpolate_color(ManimColor(BG), ManimColor(col), 0.28), 1)

        self.play(LaggedStart(*[AnimationGroup(lit(L[i], pal[i]), lit(Rr[j], pal[i])) for i, j in enumerate(partner)],
                              lag_ratio=0.45), run_time=3.0)
        self.wait(0.4)
        # dissolve into the layout of the key
        shift = RIGHT * (-xs[3] - xs[0])          # first column of the key goes to the first column on the right
        new = [c.copy() for c in Rr]
        fnew = [f.copy() for f in fr]
        for i, j in enumerate(partner):
            new[j].move_to(L[i].get_center() + shift)
            fnew[j].move_to(fl[i].get_center() + shift)
        er2 = edges(new, ER)
        self.play(FadeOut(er, fr, *Rr), run_time=0.6)
        self.play(FadeIn(er2, *fnew, *new), run_time=0.8)
        cap = recap(cap, "Aligned: side by side, only the lost charge differs", TEAL)
        charge = L[5][1][-1].get_center() + shift           # where the key has the minus sign
        halo = Circle(0.17, color=RUST, stroke_width=6).move_to(charge).set_z_index(4)
        self.play(Create(halo), fnew[6].animate.set_color(RUST), run_time=0.8)
        self.cue()


class Hungarian(Reel):
    def construct(self):
        cost = np.array([[1, 2, 9], [2, 9, 8], [7, 6, 3]])
        perms = {p: sum(cost[i, p[i]] for i in range(3)) for p in itertools.permutations(range(3))}
        best = min(perms, key=perms.get)
        greedy, used = [], set()
        for i in range(3):
            j = min((j for j in range(3) if j not in used), key=lambda j: cost[i, j])
            greedy.append(j); used.add(j)
        assert best == (1, 0, 2) and perms[best] == 7 and perms[tuple(greedy)] == 15

        ys = [1.35, -0.1, -1.55]

        def chip(s, x, y, col):
            return VGroup(RoundedRectangle(corner_radius=0.14, width=1.0, height=0.8, color=col, stroke_width=4,
                                           fill_color=PANEL, fill_opacity=1), T(s, 32)).move_to([x, y, 0]).set_z_index(2)

        L = [chip(s, -5.5, y, TEAL) for s, y in zip("ABC", ys)]
        R = [chip(s, -2.4, y, ROSE) for s, y in zip("123", ys)]
        lh = T("ground truth", 26, TEAL).move_to([-5.5, 2.2, 0])
        rh = T("extraction", 26, ROSE).move_to([-2.4, 2.2, 0])
        faint = VGroup(*[Line(a.get_center(), b.get_center(), color=SLATE, stroke_width=2, stroke_opacity=0.35)
                         for a in L for b in R])
        s, x0, y0 = 1.15, 2.1, 1.1

        def ctr(i, j):
            return np.array([x0 + j * s, y0 - i * s, 0])

        cells = [[Square(s - 0.08, stroke_width=0, fill_color=PANEL, fill_opacity=1).move_to(ctr(i, j))
                  for j in range(3)] for i in range(3)]
        num = [[T(str(cost[i, j]), 36).move_to(ctr(i, j)) for j in range(3)] for i in range(3)]
        rl = VGroup(*[T(c, 30, TEAL).move_to(ctr(i, -0.8)) for i, c in enumerate("ABC")])
        cl = VGroup(*[T(c, 30, ROSE).move_to(ctr(-0.8, j)) for j, c in enumerate("123")])
        self.play(LaggedStart(*[FadeIn(c) for c in L + R], lag_ratio=0.08), FadeIn(lh, rh), Create(faint))
        self.play(*[FadeIn(cells[i][j], num[i][j]) for i in range(3) for j in range(3)], FadeIn(rl, cl))
        cap = T("Cost matrix: a low cost means that two species match well", 30).move_to(DOWN * 3.05)
        self.play(FadeIn(cap))
        self.cue()

        def recap(old, t, col=TEXT):
            new = T(t, 30, col).move_to(DOWN * 3.05)
            self.play(FadeOut(old), FadeIn(new), run_time=0.6)
            return new

        def link(i, j, col):
            return Line(L[i].get_center(), R[j].get_center(), color=col, stroke_width=8).set_z_index(1)

        cap = recap(cap, "Greedy: each species takes the best partner still free")
        lines, marks = VGroup(), []
        for i, j in enumerate(greedy):
            ln = link(i, j, RUST)
            lines.add(ln); marks.append(cells[i][j])
            self.play(Create(ln), cells[i][j].animate.set_fill(RUST, 0.35), run_time=0.8)
        tot = T("1 + 8 + 6 = 15", 34, RUST).move_to(ctr(2.95, 1))
        self.play(FadeIn(tot))
        cap = recap(cap, "A took the only good partner of B", RUST)
        self.cue()

        self.play(FadeOut(lines), FadeOut(tot), *[m.animate.set_fill(PANEL, 1) for m in marks])
        cap = recap(cap, "Hungarian algorithm, part 1: subtract the minimum of each row")
        r1 = cost - cost.min(axis=1, keepdims=True)
        r2 = r1 - r1.min(axis=0, keepdims=True)

        def take(v, at):
            return VGroup(minus(GOLD), T(str(v), 30, GOLD)).arrange(RIGHT, buff=0.08).move_to(at)

        def update(old, new, tags):
            self.play(FadeIn(tags, scale=1.2))
            an, res = [], [row[:] for row in num]
            for i in range(3):
                for j in range(3):
                    if old[i, j] != new[i, j]:
                        t = T(str(new[i, j]), 36, GOLD if new[i, j] == 0 else TEXT).move_to(ctr(i, j))
                        an += [FadeOut(num[i][j], shift=UP * 0.2), FadeIn(t, shift=UP * 0.2)]
                        res[i][j] = t
            self.play(*an, run_time=1.1)
            self.play(FadeOut(tags), run_time=0.4)
            return res

        num = update(cost, r1, VGroup(*[take(cost[i].min(), ctr(i, 2.9)) for i in range(3)]))
        cap = recap(cap, "Part 2: subtract the minimum of each column")
        num = update(r1, r2, VGroup(*[take(r1[:, j].min(), ctr(2.8, j)) for j in range(3)]))
        cap = recap(cap, "A zero is now a pairing at no extra cost", GOLD)
        self.cue()

        assert all(r2[i, best[i]] == 0 for i in range(3))
        cap = recap(cap, "One zero per row and per column: the lowest total cost", TEAL)
        lines = VGroup()
        for i, j in enumerate(best):
            ln = link(i, j, TEAL)
            lines.add(ln)
            self.play(Create(ln), cells[i][j].animate.set_fill(TEAL, 0.35), run_time=0.7)
        back = []
        for i in range(3):
            for j in range(3):
                t = T(str(cost[i, j]), 36).move_to(ctr(i, j))
                back += [FadeOut(num[i][j]), FadeIn(t)]
        tot = T("2 + 2 + 3 = 7", 34, TEAL).move_to(ctr(2.95, 1))
        self.play(*back, FadeIn(tot))
        self.cue()


class Scoring(Reel):
    def construct(self):
        tp, fn, fp = 7, 3, 2
        cl = Circle(2.2, color=TEAL, stroke_width=5, fill_color=TEAL, fill_opacity=0.10).move_to([-4.2, -0.2, 0])
        cr = Circle(2.0, color=ROSE, stroke_width=5, fill_color=ROSE, fill_opacity=0.10).move_to([-2.0, -0.2, 0])
        P_tp = [(-3.6, .9), (-2.75, 1.0), (-3.75, .05), (-2.95, .15), (-3.55, -.75), (-2.65, -.65), (-3.1, -1.4)]
        P_fn = [(-5.5, .6), (-5.75, -.4), (-5.2, -1.2)]
        P_fp = [(-1.0, .4), (-.85, -.7)]
        d = lambda ps, col: VGroup(*[Dot([x, y, 0], radius=0.17, color=col) for x, y in ps])
        dt, dn, dp = d(P_tp, SLATE), d(P_fn, SLATE), d(P_fp, SLATE)
        a = T("ground truth: 10", 26, TEAL).move_to([-5.2, 2.35, 0])
        b = T("extracted: 9", 26, ROSE).move_to([-1.2, 2.35, 0])
        self.play(Create(cl), FadeIn(a), LaggedStart(*[FadeIn(x, scale=0.5) for x in [*dt, *dn]], lag_ratio=0.05))
        self.play(Create(cr), FadeIn(b), FadeIn(dp))
        self.play(dt.animate.set_color(TEAL), dn.animate.set_color(GOLD), dp.animate.set_color(RUST))
        lt = VGroup(*[VGroup(Dot(radius=0.14, color=c), T(s, 26)).arrange(RIGHT, buff=0.18)
                      for c, s in ((TEAL, "7 correct"), (GOLD, "3 missed"), (RUST, "2 invented"))])
        lt.arrange(RIGHT, buff=0.6).move_to([-3.2, -3.0, 0])
        self.play(FadeIn(lt))
        self.cue()

        def row(y, name, chem, frac, val, col):
            return VGroup(T(name, 34, col).move_to([0.85, y, 0], aligned_edge=LEFT),
                          T(chem, 26, SLATE).move_to([0.85, y - 0.5, 0], aligned_edge=LEFT),
                          T(f"{frac} = {val:.2f}", 34).move_to([6.25, y, 0], aligned_edge=RIGHT))

        p, r, f = tp / (tp + fp), tp / (tp + fn), 2 * tp / (2 * tp + fp + fn)
        r1 = row(1.7, "Precision", "share of extracted that is correct", "7 / 9", p, ROSE)
        r2 = row(0.2, "Recall", "share of ground truth that was found", "7 / 10", r, TEAL)
        self.play(FadeIn(r1, shift=LEFT * 0.2))
        self.play(FadeIn(r2, shift=LEFT * 0.2))
        self.cue()
        bx = RoundedRectangle(corner_radius=0.14, width=5.7, height=2.05, color=GOLD, stroke_width=4)
        bx.move_to([3.55, -1.95, 0])

        def over(a, b, pad=0.08, buff=0.1):
            """a fraction: a over b, the bar as wide as the wider one"""
            w = max(a.width, b.width) / 2 + pad
            return VGroup(a, Line(LEFT * w, RIGHT * w, color=TEXT, stroke_width=3), b).arrange(DOWN, buff=buff)

        # harmonic mean; P and R wear the colours of their definitions above
        inner = VGroup(over(T("1", 26), T("P", 28, ROSE)), T("+", 28), over(T("1", 26), T("R", 28, TEAL))).arrange(RIGHT, buff=0.16)
        assert abs(2 / (1 / p + 1 / r) - f) < 1e-9
        big = over(T("2", 30), inner, 0.1, 0.13)
        r3 = VGroup(T("F1", 42, GOLD), T("=", 34), big, T("=", 34), T(f"{f:.2f}", 44, GOLD)).arrange(RIGHT, buff=0.25)
        r3.move_to(bx)
        for m in (r3[0], r3[1], r3[3], r3[4]):      # everything on the main fraction bar
            m.set_y(big[1].get_y())
        r3.move_to(bx)
        self.play(Create(bx), FadeIn(r3))
        self.cue()
