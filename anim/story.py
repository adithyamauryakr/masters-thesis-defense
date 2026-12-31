from common import *


class MissingMiddle(Reel):
    def construct(self):
        frames, pics = film_strip()
        self.play(LaggedStart(*[FadeIn(f, shift=LEFT * 0.6) for f in frames], lag_ratio=0.12), run_time=1.6)
        first = T("reactants", 28, TEAL).next_to(frames[0], DOWN, buff=0.3)
        last = T("products", 28, ROSE).next_to(frames[4], DOWN, buff=0.3)
        self.play(FadeIn(pics[0]), FadeIn(first, shift=UP * 0.15))
        self.play(FadeIn(pics[4]), FadeIn(last, shift=UP * 0.15))
        self.cue()

        qs = VGroup(*[T("?", 80, GOLD).move_to(f[2]) for f in frames[1:4]])
        self.play(LaggedStart(*[FadeIn(q, scale=1.6) for q in qs], lag_ratio=0.3), run_time=1.4)
        br = BraceBetweenPoints(frames[1].get_corner(DL), frames[3].get_corner(DR), color=GOLD)
        mid = VGroup(T("the mechanism", 30, GOLD), T("electron flow, intermediates, transition states", 26, GOLD)).arrange(DOWN, buff=0.14).next_to(br, DOWN, buff=0.15)
        self.play(GrowFromCenter(br), FadeIn(mid))
        self.cue()

        note = T("USPTO, ORD and Pistachio: millions of reactions, no mechanisms", 32)
        note.move_to(DOWN * 2.75)
        self.play(FadeIn(note, shift=UP * 0.2), *[f.animate.set_opacity(0.28) for f in frames[1:4]])
        self.cue()


class RestoredMiddle(Reel):
    def construct(self):
        frames, pics = film_strip()
        qs = VGroup(*[T("?", 80, GOLD).move_to(f[2]) for f in frames[1:4]])
        self.add(frames, pics[0], pics[4], qs)
        self.cue()
        labels = ["electron flow", "transition state", "inversion"]
        for i, l in enumerate(labels):
            f = frames[i + 1]
            lab = T(l, 25, GOLD).next_to(f, DOWN, buff=0.3)
            self.play(FadeOut(qs[i], scale=0.4), FadeIn(pics[i + 1]),
                      Flash(f[2], color=GOLD, line_length=0.18, num_lines=16, flash_radius=1.35),
                      FadeIn(lab), run_time=1.0)
        self.cue()


class CurvedArrows(Reel):
    """SN2 at a secondary bromide with a stereocentre: orbitals, curved arrows, transition state, inversion."""

    def construct(self):
        s, y = 1.5, 0.5
        low = DOWN * 2.75
        ho = hydroxide().scale(s)
        ho.shift(np.array([-3.7, y, 0]) - ho[0].get_center())
        me = centre(-1).scale(s, about_point=ORIGIN).shift([0, y, 0])
        br = T("Br", 40, ROSE).scale(s).move_to([2.7, y, 0])
        cb = Line([0.4, y, 0], [2.1, y, 0], color=TEXT, stroke_width=6)
        l1 = VGroup(T("nucleophile", 28, TEAL), T("HOMO: lone pair n(O)", 26, SLATE)).arrange(DOWN, buff=0.14)
        l1.move_to([-3.9, -1.75, 0])
        l2 = VGroup(T("electrophile", 28, ROSE), T("LUMO: σ*(C–Br)", 26, SLATE)).arrange(DOWN, buff=0.14)
        l2.move_to([1.5, -1.75, 0])
        self.play(FadeIn(ho, shift=RIGHT * 0.4), FadeIn(me), Create(cb), FadeIn(br))
        self.play(FadeIn(l1), FadeIn(l2))
        self.cue()

        # the large back lobe of sigma*, opposite the leaving group
        lobe = Ellipse(width=1.15, height=0.62, color=GOLD, stroke_width=3, fill_color=GOLD, fill_opacity=0.18)
        lobe.move_to([-0.98, y, 0]).set_z_index(-1)
        ll = T("σ*", 26, GOLD).move_to([-1.72, y - 0.5, 0])
        a1 = curved(ho[2].get_right() + UP * 0.12 + RIGHT * 0.05, [-0.38, 0.72, 0], -1.35)
        cap = T("n(O) donates into σ*(C–Br): backside attack", 30, RUST).move_to(low)
        self.play(FadeIn(lobe, scale=0.5), FadeIn(ll))
        self.play(Create(a1), run_time=1.4)
        self.play(FadeIn(cap, shift=UP * 0.2))
        self.cue()

        a2 = curved([1.25, 0.64, 0], [2.7, 1.05, 0], -1.7)
        cap2 = T("Populating σ* breaks the C–Br bond", 30, RUST).move_to(low)
        self.play(Create(a2), FadeOut(cap), run_time=1.3)
        self.play(FadeIn(cap2))
        self.cue()

        # half-way: the transition state
        fb = DashedLine([-2.35, y, 0], [-0.42, y, 0], color=GOLD, stroke_width=6)
        self.play(FadeOut(cap2, l1, l2, lobe, ll, a1, a2), run_time=0.5)
        self.play(ho[0].animate.shift(RIGHT * 0.45), FadeOut(ho[1]), ReplacementTransform(ho[2], fb),
                  Transform(me, centre(0).scale(s, about_point=ORIGIN).shift([0, y, 0])),
                  Transform(cb, DashedLine([0.42, y, 0], [2.35, y, 0], color=GOLD, stroke_width=6)),
                  br.animate.shift(RIGHT * 0.3), run_time=1.6)

        def bracket(x, d):
            return VMobject(color=SLATE, stroke_width=4).set_points_as_corners(
                [[x + d, 2.45, 0], [x, 2.45, 0], [x, -1.45, 0], [x + d, -1.45, 0]])

        ts = VGroup(bracket(-4.4, 0.25), bracket(4.4, -0.25), T("‡", 40, SLATE).move_to([4.72, 2.3, 0]))
        for x in (-3.25, 3.0):
            ts.add(VGroup(T("δ", 28, GOLD), minus(GOLD, 0.15)).arrange(RIGHT, buff=0.06).move_to([x, 1.3, 0]))
        cap3 = MT("Transition state: R<sup>1</sup>, R<sup>2</sup> and H in one plane, two partial bonds", 30).move_to(low)
        self.play(FadeIn(ts), FadeIn(cap3))
        self.cue()

        nb = Line([-2.0, y, 0], [-0.45, y, 0], color=TEXT, stroke_width=6)
        pair = VGroup(Dot(radius=0.08, color=GOLD), Dot(radius=0.08, color=GOLD)).arrange(DOWN, buff=0.14)
        end = br.copy().shift(RIGHT * 0.65)
        pair.next_to(end, LEFT, buff=0.14)
        self.play(FadeOut(ts, cap3), run_time=0.5)
        self.play(ho[0].animate.shift(RIGHT * 0.5), ReplacementTransform(fb, nb), FadeOut(cb),
                  Transform(me, centre(1).scale(s, about_point=ORIGIN).shift([0, y, 0])),
                  br.animate.move_to(end), FadeIn(pair), run_time=1.6)
        mn = minus(ROSE, 0.25).next_to(br, RIGHT, buff=0.1).shift(UP * 0.25)
        cap4 = T("One concerted step, inversion at carbon", 30).move_to(low)
        self.play(FadeIn(mn), FadeIn(cap4, shift=UP * 0.2))
        self.cue()


class PixelsNotChemistry(Reel):
    def construct(self):
        from PIL import Image
        root = Path(__file__).resolve().parents[1]      # the thesis is two levels up, or next door in ../report
        src = next(p for p in (root / t / "figures/appendix/dieckmann_condensation.png" for t in ("../..", "../report")) if p.exists())
        im = Image.open(src).convert("RGB").crop((36, 56, 276, 236))      # 240 x 180
        # draw the curved arrows of the crop at full size
        def mob(img, px):
            small = img.resize(px, Image.BOX)
            m = ImageMobject(np.array(small.resize((1200, 900), Image.NEAREST)))
            m.height = 4.6
            return m.move_to([-3.4, -0.35, 0])
        sharp = ImageMobject(np.array(im.resize((1200, 900), Image.LANCZOS)))
        sharp.height = 4.6
        sharp.move_to([-3.4, -0.35, 0])
        you = T("What a chemist sees", 30, TEAL).move_to([3.5, 1.9, 0])
        pts = VGroup(*[on_line(t, 0.55, 1.0 - 0.6 * k, 28, font=FONT) for k, t in enumerate(("alkoxide removes the α-hydrogen", "C–H electrons form the C=C bond", "C=O π electrons move to oxygen", "an ester enolate results"))])
        self.play(FadeIn(sharp, scale=0.96), FadeIn(you))
        self.play(LaggedStart(*[FadeIn(p, shift=LEFT * 0.2) for p in pts], lag_ratio=0.5))
        self.cue()

        comp = T("What the LLM is given (simplified)", 27, RUST).move_to(you)
        cur = sharp
        self.play(FadeOut(pts), FadeTransform(you, comp))
        for px in ((80, 60), (40, 30)):
            nxt = mob(im, px)
            self.play(FadeIn(nxt), run_time=0.7)
            self.remove(cur)
            cur = nxt
        grey = np.array(im.resize((40, 30), Image.BOX).convert("L"))
        # a patch across the arrow at the hydrogen; show its true pixel values
        r0, c0 = 12, 18
        h = 4.6 / 30
        tl = cur.get_corner(UL)
        box = Rectangle(width=7 * h, height=6 * h, color=RUST, stroke_width=5)
        box.move_to(tl + np.array([(c0 + 3.5) * h, -(r0 + 3) * h, 0]))
        grid = VGroup()
        for i in range(6):
            for j in range(7):
                v = int(grey[r0 + i, c0 + j])
                cell = Square(0.62, stroke_width=1, stroke_color=SLATE, fill_opacity=1,
                              fill_color=rgb_to_color([v / 255] * 3))
                cell.move_to([1.65 + j * 0.62, 1.05 - i * 0.62, 0])
                grid.add(VGroup(cell, T(str(v), 20, TEXT if v > 130 else BG).move_to(cell)))
        self.play(Create(box))
        self.play(TransformFromCopy(box, SurroundingRectangle(grid, color=RUST, buff=0.03)),
                  LaggedStart(*[FadeIn(g) for g in grid], lag_ratio=0.015), run_time=1.6)
        cap = T("no atoms, bonds or arrows", 28).move_to([3.5, -2.95, 0])
        self.play(FadeIn(cap))
        self.cue()


class MechJson(Reel):
    def construct(self):
        # left: the drawing; right: the record that grows from it
        o = atom("O", [-6.0, 1.3, 0], TEAL)
        c = atom("C", [-3.9, 1.3, 0])
        b = atom("Br", [-2.2, 1.3, 0], ROSE, size=24)
        cb = bond(c, b)
        mn = minus(TEAL).move_to([-6.4, 1.68, 0])
        self.play(FadeIn(o, mn), FadeIn(c, b), Create(cb))
        m1 = on_line("M_01", -6.0, 0.68, 22, TEAL, center=True)
        m2 = on_line("M_02", -3.05, 0.68, 22, SLATE, center=True)

        panel = RoundedRectangle(corner_radius=0.12, width=6.5, height=6.1, stroke_width=0,
                                 fill_color=PANEL, fill_opacity=1).move_to([3.1, -0.55, 0])

        def block(lines, y):
            g = VGroup()
            for k, (txt, col) in enumerate(lines):
                g.add(on_line(txt, 0.05, y - k * 0.42, 23, col))
            return g

        j1 = block([("molecules", GOLD),
                    ("  M_01  atoms: O0 (charge -1)", TEXT),
                    ("  M_02  atoms: C0, Br1", TEXT),
                    ("        bonds: C0-Br1, order 1", TEXT)], 2.05)
        j2 = block([("step", GOLD),
                    ("  from: M_01, M_02", TEXT),
                    ("  to:   M_03, M_04", TEXT)], 0.07)
        j3 = block([("curved arrows", GOLD),
                    ("  M_01.O0     -> M_02.C0", RUST),
                    ("    lone_pair_to_bond, 2 e", TEXT),
                    ("  M_02.C0-Br1 -> M_02.Br1", RUST),
                    ("    bond_to_lone_pair, 2 e", TEXT)], -1.49)
        self.play(FadeIn(m1), FadeIn(m2), FadeIn(panel))
        self.play(LaggedStart(*[FadeIn(x, shift=LEFT * 0.2) for x in j1], lag_ratio=0.35))
        self.cue()

        # reaction step below
        ar = Arrow([-4.1, 0.25, 0], [-4.1, -0.75, 0], color=SLATE, stroke_width=5, buff=0)
        o2 = atom("O", [-6.0, -1.35, 0], TEAL)
        c2 = atom("C", [-4.6, -1.35, 0])
        b2 = atom("Br", [-2.6, -1.35, 0], ROSE, size=24)
        mb = minus(ROSE).move_to([-2.15, -0.98, 0])
        oc = bond(o2, c2)
        m3 = on_line("M_03", -5.3, -1.97, 22, SLATE, center=True)
        m4 = on_line("M_04", -2.6, -1.97, 22, ROSE, center=True)
        self.play(GrowArrow(ar), FadeIn(o2, c2, b2, mb, m3, m4), Create(oc))
        self.play(LaggedStart(*[FadeIn(x, shift=LEFT * 0.2) for x in j2], lag_ratio=0.35))
        self.cue()

        a1 = curved([-5.75, 1.6, 0], [-4.05, 1.68, 0], -1.3)
        a2 = curved([-3.05, 1.38, 0], [-2.2, 1.66, 0], -1.9)
        self.play(Create(a1), Create(a2))
        self.play(LaggedStart(*[FadeIn(x, shift=LEFT * 0.2) for x in j3], lag_ratio=0.35))
        self.cue()

        # zoom out: a full scheme is a network
        self.play(*[FadeOut(m) for m in list(self.mobjects)])
        pos = {1: (-5.4, 0.9), 2: (-5.4, -1.3), 3: (-2.6, -0.2), 4: (0.2, 1.1), 5: (0.2, -1.5),
               6: (3.0, 1.1), 7: (3.0, -1.5), 8: (5.6, 1.1), 9: (5.6, -1.5)}
        cols = {1: TEAL, 2: TEAL, 4: GOLD, 6: GOLD, 8: GOLD}
        n = {}
        for k, p in pos.items():
            col = cols.get(k, SLATE)
            n[k] = VGroup(Circle(0.42, color=col, stroke_width=4, fill_color=PANEL, fill_opacity=1),
                          M(str(k), 26)).move_to([*p, 0]).set_z_index(2)
        es = [(1, 3), (2, 3), (3, 4), (3, 5), (4, 6), (5, 7), (6, 8), (7, 9)]
        ed = VGroup(*[Arrow(n[i].get_center(), n[j].get_center(), buff=0.5, color=SLATE, stroke_width=4,
                            max_tip_length_to_length_ratio=0.12) for i, j in es])
        self.play(LaggedStart(*[FadeIn(n[k], scale=0.6) for k in n], lag_ratio=0.08))
        self.play(LaggedStart(*[GrowArrow(e) for e in ed], lag_ratio=0.1))
        t1 = T("favoured pathway", 26, GOLD).move_to([1.6, 1.85, 0])
        t2 = T("unfavoured pathway", 26, SLATE).move_to([1.6, -2.25, 0])
        cap = T("One reaction network", 30)
        cap.move_to(DOWN * 3.1)
        self.play(FadeIn(t1, t2, cap))
        self.cue()
