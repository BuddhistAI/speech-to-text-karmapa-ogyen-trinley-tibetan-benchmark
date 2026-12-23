"""Make the BuddhistAI platform upload files from private/test.jsonl and audio/.

python3 scripts/make_upload.py

Writes dist/inputs.jsonl, dist/ground_truth.jsonl (private) and dist/media.zip.
"""
import json, sys, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
test = ROOT / "private/test.jsonl"
items = [json.loads(l) for l in test.read_text(encoding="utf-8").splitlines() if l.strip()] if test.exists() else []
if not items:
    sys.exit("No checked transcripts yet: run scripts/import_sheet.py and scripts/build_test.py first.")
missing = [i["input"] for i in items if not (ROOT / i["input"]).is_file()]
if missing:
    sys.exit("Missing audio, run scripts/get_audio.py: " + ", ".join(missing))
out = ROOT / "dist"
out.mkdir(exist_ok=True)
inputs, truth = [], []
for i in items:
    m = i["metadata"]
    inputs.append({"id": i["id"], "input": {"category": m["topic"], "audio_len": round(m["end"] - m["start"], 1)}, "media": i["input"]})
    truth.append({"id": i["id"], "reference": i["target"]})
for name, rows in (("inputs.jsonl", inputs), ("ground_truth.jsonl", truth)):
    (out / name).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8", newline="\n")
with zipfile.ZipFile(out / "media.zip", "w", zipfile.ZIP_STORED) as z:
    for i in items:
        z.write(ROOT / i["input"], i["input"])
print(f"{len(items)} clips written to dist/")
