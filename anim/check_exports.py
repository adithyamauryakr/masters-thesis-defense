"""Looks for blank slides in defense.pptx and defense.pdf (needs pdftoppm)."""
import glob
import io
import subprocess
import tempfile
from pathlib import Path

import numpy as np
from PIL import Image
from pptx import Presentation

ROOT = Path(__file__).resolve().parents[1]


def empty(img):
    a = np.asarray(img.convert("L").resize((480, 270)))
    return (a[54:243] < 235).mean() < 0.004   # the part between title and footer


stills, clips = [], 0
for i, s in enumerate(Presentation(ROOT / "defense.pptx").slides, 1):
    if any("mp4" in str(r.target_part.partname) for r in s.part.rels.values()):
        clips += 1
        continue
    pic = next(x for x in s.shapes if x.shape_type == 13)
    if empty(Image.open(io.BytesIO(pic.image.blob))):
        stills.append(i)
print(f"pptx: {clips} clips, blank still slides: {stills or 'none'}")
with tempfile.TemporaryDirectory() as d:
    subprocess.run(["pdftoppm", "-r", "40", str(ROOT / "defense.pdf"), f"{d}/p"], check=True)
    files = sorted(glob.glob(f"{d}/p-*"))
    print(f"pdf: {len(files)} pages, blank: {[i for i, f in enumerate(files, 1) if empty(Image.open(f))] or 'none'}")
