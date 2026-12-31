"""Shared look and helpers for every defense animation.

Each scene calls self.cue() where the talk should pause. The cue times are
written to cues/, and components/ClipPlayer.vue turns them into clicks.
Keep the area above y = 2.8 empty: the slide title sits there.
"""
import json
from pathlib import Path

import numpy as np
from manim import *

BG = "#FFFFFF"       # background; must equal --bg in style.css
PANEL = "#F4F0EC"    # fill of atoms, cells, boxes
TEXT = "#26292E"
SLATE = "#465A64"
RUST = "#A34C3F"
TEAL = "#2D7D8B"
ROSE = "#B4566A"
GOLD = "#8F6110"
VIOLET = "#7562A8"
GREEN = "#4F8F5F"
FONT = "CMU Sans Serif"
MONO = "CMU Typewriter Text"
OUT = Path(__file__).resolve().parents[1] / "cues"

config.background_color = BG


def T(s, size=28, color=TEXT, **kw):
    # Laid out large, then scaled: Pango spaces small text unevenly.
    # Pango also wraps very wide text, so fall back to a smaller layout size.
    kw.setdefault("font", FONT)
    for k in (4, 2, 1):
        t = Text(s, font_size=size * k, color=color, **kw).scale(1 / k)
        if t.height < size / 45:
            break
    return t


def MT(s, size=28, color=TEXT):
    """Text with Pango markup: <sub>, <sup>, <i>."""
    return MarkupText(s, font_size=size * 2, color=color, font=FONT).scale(0.5)


def minus(color=TEXT, w=0.17):
    """A drawn minus sign: the CMU fonts have no such glyph."""
    return Line(LEFT * w / 2, RIGHT * w / 2, color=color, stroke_width=4)


def M(s, size=24, color=TEXT, **kw):
    return T(s, size, color, font=MONO, **kw)


def on_line(s, x, y, size=24, color=TEXT, font=MONO, center=False):
    """One line of text on a shared baseline: placed by a hidden bar, not by its own letter shapes.
    Leading spaces count, so monospaced lines keep their columns."""
    t = T("|" + s, size, color, font=font)
    t.shift(np.array([x, y, 0]) - t[0].get_center())
    t = VGroup(*t[1:])
    return t.set_x(x) if center else t


class Reel(Scene):
    def setup(self):
        self.cues = []

    def cue(self):
        """A pause: hold the frame so the player can stop anywhere inside it."""
        self.wait(0.3)
        self.cues.append(round(self.renderer.time, 3))
        self.wait(0.3)

    def tear_down(self):
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / f"{type(self).__name__}.json").write_text(json.dumps(self.cues))


def atom(sym, pos, color=TEXT, r=0.32, size=28):
    c = Circle(r, color=color, stroke_width=3.5, fill_color=PANEL, fill_opacity=1)
    return VGroup(c, T(sym, size)).move_to(pos).set_z_index(2)


def bond(a, b, color=SLATE, w=5):
    return Line(a.get_center(), b.get_center(), color=color, stroke_width=w).set_z_index(1)


def curved(start, end, angle, color=RUST, w=6):
    return CurvedArrow(start, end, angle=angle, color=color, stroke_width=w,
                       tip_length=0.24).set_z_index(4)


# ---- the running example: HO(-) + R1R2CH-Br -> HO-CHR1R2 + Br(-) -----------
def hydroxide(charged=True, dots=True):
    g = VGroup(T("HO", 40, TEAL))
    if charged:
        g.add(minus(TEAL).next_to(g[0], RIGHT, buff=0.06).shift(UP * 0.3))
    if dots:
        g.add(VGroup(Dot(radius=0.055, color=GOLD), Dot(radius=0.055, color=GOLD))
              .arrange(DOWN, buff=0.1).next_to(g[0], RIGHT, buff=0.1))
    return g


def centre(flip=0.0):
    """Stereocentre: R1 in the plane, R2 on a wedge (front), H on a hash (back).
    flip: -1 leans left, 0 planar, 1 leans right. R2 stays in front, as in a real inversion."""
    c = T("C", 40)
    hs, ls = VGroup(), VGroup()
    for kind, v in (("plane", (0.33 * flip, 0.92)), ("wedge", (-0.30 + 0.38 * flip, -0.88 + 0.2 * max(0, -flip))),
                    ("hash", (0.30 + 0.38 * flip, -0.88 + 0.2 * max(0, flip)))):
        v = np.array([*v, 0])
        a, b = v * 0.36, v * 0.76
        n = np.array([-v[1], v[0], 0]) / np.linalg.norm(v)
        if kind == "plane":
            ls.add(Line(a, b, color=TEXT, stroke_width=4))
        elif kind == "wedge":
            ls.add(Polygon(a, b + n * 0.085, b - n * 0.085, stroke_width=0, fill_color=TEXT, fill_opacity=1))
        else:                           # bars as filled shapes, so that they scale with the drawing
            u, bars = (b - a) / np.linalg.norm(b - a) * 0.014, VGroup()
            for t in np.linspace(0.06, 1, 6):
                m, w = a + (b - a) * t, n * (0.012 + 0.073 * t)
                bars.add(Polygon(m - u + w, m + u + w, m + u - w, m - u - w, stroke_width=0, fill_color=TEXT, fill_opacity=1))
            ls.add(bars)
        g = {"plane": MT("R<sup>1</sup>", 30, VIOLET), "wedge": MT("R<sup>2</sup>", 30, GREEN), "hash": T("H", 30)}[kind]
        hs.add(g.shift(v - g[0].get_center() + (np.array([-0.14, -0.16, 0]) if kind == "wedge" else 0)))      # the letter sits at the end of the bond, the superscript beside it
    return VGroup(c, ls, hs)


def film_frame(w=2.3, h=2.6, color=BG):
    box = Rectangle(width=w, height=h, stroke_width=0, fill_color="#2B2F36", fill_opacity=1)
    n = 6
    holes = VGroup(*[
        RoundedRectangle(corner_radius=0.04, width=0.2, height=0.15, stroke_width=0,
                         fill_color=color, fill_opacity=0.95)
        .move_to([-w / 2 + (i + 0.5) * w / n, s * (h / 2 - 0.16), 0])
        for s in (1, -1) for i in range(n)])
    gate = RoundedRectangle(corner_radius=0.08, width=w - 0.14, height=h - 0.66,
                            stroke_width=0, fill_color=BG, fill_opacity=1)
    return VGroup(box, holes, gate)


def film_pictures():
    """The five frames of the reaction, first to last."""
    def pic(*parts):
        return VGroup(*parts)

    p1 = pic(hydroxide().move_to(LEFT * 1.5), centre(-1),
             Line(RIGHT * 0.3, RIGHT * 0.95, color=TEXT, stroke_width=4),
             T("Br", 40, ROSE).move_to(RIGHT * 1.35))
    p2 = p1.copy()
    p2.add(curved([-1.0, 0.25, 0], [-0.2, 0.3, 0], -1.6),
           curved([0.62, 0.12, 0], [1.35, 0.35, 0], -1.9))
    p3 = pic(hydroxide(False, False).move_to(LEFT * 1.5), centre(0),
             DashedLine(LEFT * 1.05, LEFT * 0.3, color=GOLD, stroke_width=5),
             DashedLine(RIGHT * 0.3, RIGHT * 1.0, color=GOLD, stroke_width=5),
             T("Br", 40, ROSE).move_to(RIGHT * 1.4))
    p4 = pic(hydroxide(False, False).move_to(LEFT * 1.4), centre(1),
             Line(LEFT * 0.95, LEFT * 0.3, color=TEXT, stroke_width=4),
             T("Br", 40, ROSE).move_to(RIGHT * 1.5), minus(ROSE).move_to(RIGHT * 1.88 + UP * 0.24))
    p5 = p4.copy()
    p5[3].shift(RIGHT * 0.35)
    p5[4].shift(RIGHT * 0.35)
    return [p.scale(0.5) for p in (p1, p2, p3, p4, p5)]


def film_strip():
    frames = VGroup(*[film_frame() for _ in range(5)]).arrange(RIGHT, buff=0.06).move_to(UP * 0.35)
    pics = film_pictures()
    for f, p in zip(frames, pics):
        p.scale_to_fit_width(min(p.width, 1.98)).move_to(f[2])
    return frames, pics
