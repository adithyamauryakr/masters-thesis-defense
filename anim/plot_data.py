"""Numbers for the dot plots on the backup slides, read from the thesis results.

    anim/.venv/Scripts/python.exe anim/plot_data.py   ->  plot_data.json
"""
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
tex = (ROOT / "../../generated/results_commands.tex").read_text("utf8")
raw = {k: float(v) for k, v in re.findall(r"\\newcommand\{\\(\w+)Raw\}\{(-?[\d.]+)\}", tex)}

COMP = {"Mol": "Species found", "Exact": "Exact molecule", "Atoms": "Atoms", "Bonds": "Bonds", "Charge": "Formal charges",
        "Stereo": "Bond stereo", "Steps": "Reaction steps", "Arrows": "Curved arrows"}
IMG = ["ImgZero", "ImgOne", "ImgFew", "WedgeOne", "WedgeFew", "Review"]


def rows(f):
    return [{"name": n, "v": f(k)} for k, n in COMP.items()]


def image_f1(model, k):
    v = [raw[f"{model}{m}{k}FMacro"] for m in IMG]
    lo, hi = raw[f"{model}ImgRange{k}MinMacro"], raw[f"{model}ImgRange{k}MaxMacro"]
    assert abs(min(v) - lo) < 1e-6 and abs(max(v) - hi) < 1e-6, (model, k, v, lo, hi)  # same six variants as the thesis plot
    return v


out = {
    "components": rows(lambda k: [raw[f"{m}ImgZero{k}FMacro"] for m in ("Claude", "Gpt", "Qwen", "Gemma")]),
    "svg": {m: rows(lambda k: [*image_f1(m, k), raw[f"{s}{k}FMacro"]]) for m, s in (("Claude", "ClaudeGptSvg"), ("Gpt", "GptSvgDirect"))},
    "errors": {m: [r for r in rows(lambda k: [raw[f"{m}Missed{k}"], raw[f"{m}Invented{k}"]])] for m in ("Claude", "Gpt")},
}
LADDER = {
    "molLadder": {"Mol": "Species found", "Conn": "+ connectivity", "Skel": "+ skeleton", "Struct": "+ structure", "Exact": "+ every detail"},
    "arrowLadder": {"ArrowsMolecule": "Right molecules", "ArrowsElement": "+ right elements", "ArrowsAnyStep": "+ right atoms", "ArrowsNoCount": "+ right step", "Arrows": "+ electron count"},
}
for name, lv in LADDER.items():
    out[name] = {m: [{"name": n, "v": [raw[f"{m}{i}{k}FMacro"] for i in IMG] + [raw[f"{s}{k}FMacro"]]} for k, n in lv.items()]
                 for m, s in (("Claude", "ClaudeGptSvg"), ("Gpt", "GptSvgDirect"))}
WITH_CONN = {"Mol": "Species found", "Conn": "Connectivity", **{k: v for k, v in COMP.items() if k != "Mol"}}
out["models"] = [{"name": n, "v": [raw[f"{m}Shared{k}FMacro"] for m in ("Claude", "Gpt")]} for k, n in WITH_CONN.items()]
out["canon"] = [{"name": n, "v": [raw[f"Strict{k}FMacro"], raw[f"Shared{k}FMacro"]]} for k, n in WITH_CONN.items()]
with open(ROOT / "../../figures/results/00_ground_truth/features_per_reaction.csv", encoding="utf8") as fh:
    gt = list(csv.DictReader(fh))
assert len(gt) == 22
FEAT = {"Conditions on steps": "Conditions", "Formal charges": "Formal charges", "Stereo wedges": "Stereo wedges", "Resonance": "Resonance",
        "Transition states": "Transition states", "Equilibria": "Equilibria", "Alternative pathways": "Competing paths", "Metals": "Metals", "Radical arrows": "Radical arrows"}
out["features"] = sorted(({"name": n, "v": [sum(float(r[k]) > 0 for r in gt)]} for k, n in FEAT.items()), key=lambda r: -r["v"][0])
(ROOT / "plot_data.json").write_text(json.dumps(out, indent=1), "utf8")
print("plot_data.json written")
