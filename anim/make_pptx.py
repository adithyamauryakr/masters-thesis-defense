"""Step 2 of `npm run pptx`: builds defense.pptx from .pptx-build/.

One PowerPoint slide per click. Animations are video clips that start on their
own and hold their last frame. Speaker notes come from NOTES.md, click by click.
"""
import glob
import json
import re
import uuid
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from pathlib import Path

import av
import numpy as np
from lxml import etree
from PIL import Image
from pptx import Presentation
from pptx.oxml.ns import qn
from pptx.util import Emu, Inches, Pt

ROOT = Path(__file__).resolve().parents[1]
B = ROOT / ".pptx-build"
cap = json.loads((B / "states.json").read_text("utf8"))
states = {int(k): v for k, v in cap["states"].items()}
SPEED = float(re.search(r"SPEED = ([\d.]+)", (ROOT / "components/ClipPlayer.vue").read_text("utf8"))[1])
W, H = 1920, 1080
P = "http://schemas.openxmlformats.org/presentationml/2006/main"


def write_clip(path, frames, fps):
    """H.264, 8-bit 4:2:0, tagged BT.709: what PowerPoint plays everywhere."""
    first = None
    with av.open(str(path), "w", options={"movflags": "+faststart"}) as out:
        s = out.add_stream("libx264", rate=fps, options={"crf": "15", "preset": "fast"})
        s.width, s.height, s.pix_fmt = W, H, "yuv420p"
        cc = s.codec_context
        cc.colorspace, cc.color_primaries, cc.color_trc, cc.color_range = 1, 1, 1, 1
        n = 0
        for rgb in frames:
            if first is None:
                first = rgb
            f = av.VideoFrame.from_ndarray(rgb, format="rgb24").reformat(format="yuv420p", dst_colorspace="ITU709")
            out.mux(s.encode(f))
            n += 1
        out.mux(s.encode())
    Image.fromarray(first).save(path.with_suffix(".png"))
    return n / float(fps)


def reel_clip(n, c, name):
    cues = json.loads((ROOT / f"cues/{name}.json").read_text())
    if c >= len(cues):
        a = b = cues[-1]          # the film is over; only the text on top changes
    else:
        a, b = (cues[c - 1] if c else 0), cues[c]
    over = np.asarray(Image.open(B / f"{n}-{c}-overlay.png").convert("RGB")).astype(np.uint16)

    def frames():
        with av.open(str(ROOT / f"public/video/{name}.mp4")) as src:
            src.seek(int(a * 1_000_000))   # nearest keyframe before the start
            for f in src.decode(video=0):
                if f.time > b + 0.01:
                    break
                if f.time >= a - 0.001:
                    rgb = f.to_ndarray(format="rgb24", src_colorspace="ITU709").astype(np.uint16)
                    yield (rgb * over // 255).astype(np.uint8)   # both sit on white
    if a == b:
        Image.fromarray(next(frames())).save(B / f"{n}-{c}.png")
        return None
    path = B / f"{n}-{c}.mp4"
    return path, write_clip(path, frames(), Fraction(30 * SPEED).limit_denominator(100))


def bar_clip(n, c):
    files = sorted(glob.glob(str(B / f"{n}-{c}-f*.png")))
    path = B / f"{n}-{c}.mp4"
    return path, write_clip(path, (np.asarray(Image.open(f).convert("RGB")) for f in files), cap["fps"])


def job(key):
    n, c = key
    st = states[n][c]
    return key, reel_clip(n, c, st["clip"]) if st["clip"] else bar_clip(n, c) if st["frames"] else None


keys = [(n, c) for n in sorted(states) for c in range(len(states[n]))]
with ThreadPoolExecutor(6) as ex:
    clips = dict(ex.map(job, keys))

# ---- notes, split at every click -------------------------------------------
md = (ROOT / "NOTES.md").read_text("utf8")
notes = {}
for m in re.finditer(r"^### (\d+)\. (.*?)\n(.*?)(?=^### |^---)", md, re.M | re.S):
    parts = re.split(r"\*\*Click\.\*\*", m[3])
    parts = [re.sub(r"\*+([^*]+)\*+", r"\1", p).strip() for p in parts]
    n = int(m[1])
    assert len(parts) == len(states[n]), f"NOTES.md slide {n}: {len(parts) - 1} clicks, deck has {len(states[n]) - 1}"
    parts[0] = f"[{m[2]}]\n{parts[0]}".strip()
    notes[n] = parts

# ---- PowerPoint --------------------------------------------------------------
prs = Presentation()
prs.slide_width, prs.slide_height = Inches(13.333), Inches(7.5)
layout = next(l for l in prs.slide_layouts if l.name == "Title Only")
FULL = dict(left=0, top=0, width=prs.slide_width, height=prs.slide_height)

AUTOPLAY = """<p:timing xmlns:p="{P}"><p:tnLst><p:par><p:cTn id="1" dur="indefinite" restart="never" nodeType="tmRoot"><p:childTnLst>
<p:seq concurrent="1" nextAc="seek"><p:cTn id="2" dur="indefinite" nodeType="mainSeq"><p:childTnLst><p:par><p:cTn id="3" fill="hold">
<p:stCondLst><p:cond delay="indefinite"/><p:cond evt="onBegin" delay="0"><p:tn val="2"/></p:cond></p:stCondLst><p:childTnLst><p:par><p:cTn id="4" fill="hold">
<p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst><p:par><p:cTn id="5" presetID="1" presetClass="mediacall" presetSubtype="0" fill="hold" nodeType="afterEffect">
<p:stCondLst><p:cond delay="0"/></p:stCondLst><p:childTnLst><p:cmd type="call" cmd="playFrom(0.0)"><p:cBhvr><p:cTn id="6" dur="{ms}" fill="hold"/>
<p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl></p:cBhvr></p:cmd></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn></p:par></p:childTnLst></p:cTn>
<p:prevCondLst><p:cond evt="onPrev" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:prevCondLst>
<p:nextCondLst><p:cond evt="onNext" delay="0"><p:tgtEl><p:sldTgt/></p:tgtEl></p:cond></p:nextCondLst></p:seq>
<p:video><p:cMediaNode vol="80000"><p:cTn id="7" fill="hold" display="0"><p:stCondLst><p:cond delay="indefinite"/></p:stCondLst></p:cTn>
<p:tgtEl><p:spTgt spid="{sid}"/></p:tgtEl></p:cMediaNode></p:video></p:childTnLst></p:cTn></p:par></p:tnLst></p:timing>"""


def xml(s):
    return etree.fromstring(re.sub(r">\s+<", "><", s))


first_of = {}
for n, c in keys:
    st, clip = states[n][c], clips[(n, c)]
    sl = prs.slides.add_slide(layout)
    first_of.setdefault(n, len(prs.slides))
    title = re.sub(r"\s+", " ", st["title"]) or "The Missing Middle"
    # a real title, parked above the slide: gives names in the slide list and to screen readers
    t = sl.shapes.title
    t.text_frame.text = title
    t.left, t.top, t.width, t.height = 0, -Inches(0.7), prs.slide_width, Inches(0.5)
    t.text_frame.paragraphs[0].runs[0].font.size = Pt(18)
    if clip:
        path, secs = clip
        pic = sl.shapes.add_movie(str(path), **FULL, poster_frame_image=str(path.with_suffix(".png")), mime_type="video/mp4")
        cnv = pic._element.nvPicPr.cNvPr
        for h in cnv.findall(qn("a:hlinkClick")):
            cnv.remove(h)         # otherwise a mouse click pauses the clip instead of going on
        for old in sl._element.findall(qn("p:timing")):
            sl._element.remove(old)
        timing = xml(AUTOPLAY.format(P=P, ms=round(secs * 1000), sid=pic.shape_id))
    else:
        pic = sl.shapes.add_picture(str(B / f"{n}-{c}.png"), **FULL)
        cnv, timing = pic._element.nvPicPr.cNvPr, None
    cnv.set("descr", title)
    # fade between slides and builds; clips follow each other without a seam
    after = sl._element.find(qn("p:clrMapOvr"))
    if not (clip and c):
        tr = xml(f'<p:transition xmlns:p="{P}" spd="fast"><p:fade/></p:transition>')
        after.addnext(tr)
        after = tr
    if timing is not None:
        after.addnext(timing)
    if n in notes:
        sl.notes_slide.notes_text_frame.text = notes[n][c]

# sections, so the acts can be found quickly
ids = [e.get("id") for e in prs.slides._sldIdLst]
P14 = "http://schemas.microsoft.com/office/powerpoint/2010/main"
starts = [("Act I", 1), ("Act II", 10), ("Act III", 20), ("Backup", 31)]
sec = f'<p:ext xmlns:p="{P}" uri="{{521415D9-36F7-43E2-AB2F-B90AF26B5E84}}"><p14:sectionLst xmlns:p14="{P14}">'
for i, (name, n) in enumerate(starts):
    a = first_of[n] - 1
    z = first_of[starts[i + 1][1]] - 1 if i + 1 < len(starts) else len(ids)
    sec += (f'<p14:section name="{name}" id="{{{str(uuid.uuid4()).upper()}}}"><p14:sldIdLst>'
            + "".join(f'<p14:sldId id="{x}"/>' for x in ids[a:z]) + "</p14:sldIdLst></p14:section>")
root = prs.part._element
ext = root.find(qn("p:extLst"))
if ext is None:
    ext = etree.SubElement(root, qn("p:extLst"))
ext.append(etree.fromstring(sec + "</p14:sectionLst></p:ext>"))

cp = prs.core_properties
cp.title, cp.author = "The Missing Middle", "Adithya Maurya K R"
prs.save(ROOT / "defense.pptx")
print(f"defense.pptx: {len(ids)} slides, {sum(bool(v) for v in clips.values())} clips, "
      f"{(ROOT / 'defense.pptx').stat().st_size / 1e6:.0f} MB; backup slides start at {first_of[31]}; " + ", ".join(f"{n} is {first_of[n]}" for n in (32, 41, 42, 43, 44, 45, 46)))
