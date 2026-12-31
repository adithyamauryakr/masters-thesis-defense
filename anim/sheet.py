"""Contact sheet of the frame at every cue: python sheet.py OUTDIR Scene..."""
import json, sys
from pathlib import Path
import av
from PIL import Image
ROOT = Path(__file__).resolve().parents[1]; V = ROOT / "public/video"
out = Path(sys.argv[1]); out.mkdir(exist_ok=True, parents=True)
for s in sys.argv[2:]:
    cues = json.loads((ROOT / "cues" / f"{s}.json").read_text()); want = list(cues); ims = []
    with av.open(str(V / f"{s}.mp4")) as c:
        for fr in c.decode(video=0):
            if want and fr.time >= want[0]:
                ims.append(fr.to_image().resize((854, 480))); want.pop(0)
    rows = (len(ims) + 1) // 2
    sh = Image.new("RGB", (1718, rows * 490), "#777")
    for i, m in enumerate(ims): sh.paste(m, ((i % 2) * 864, (i // 2) * 490))
    sh.save(out / f"{s}.png"); print(s, len(cues), cues)
