"""Write private/test.jsonl from private/transcripts.tsv: rows with keep = y and a transcript.

The `draft` column is never used: a person must copy or write the text into `transcript`.
"""
import csv, json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
clips = {c["id"]: c for c in (json.loads(l) for l in (ROOT / "review/clips.jsonl").read_text(encoding="utf-8").splitlines() if l.strip())}
with open(ROOT / "private/transcripts.tsv", encoding="utf-8-sig", newline="") as f:
    rows = [r for r in csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE)
            if (r["keep"] or "").strip().lower() == "y" and (r["transcript"] or "").strip()]
with open(ROOT / "private/test.jsonl", "w", encoding="utf-8", newline="\n") as f:
    for r in rows:
        c = clips[r["id"]]
        meta = {"subset": (r["setting"] or "").strip() or "all", "topic": (r["topic"] or "").strip(),
                "audio_quality": (r["audio_quality"] or "").strip(), "url": c["url"], "start": c["start"], "end": c["end"]}
        f.write(json.dumps({"id": r["id"], "input": f"audio/{r['id']}.flac", "target": r["transcript"].strip(), "metadata": meta}, ensure_ascii=False) + "\n")
print(len(rows), "items")
