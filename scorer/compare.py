"""Rank several speech-to-text systems on this benchmark.

python3 scorer/compare.py systems/*.jsonl

Each file is one system's predictions: {"id": ..., "output": ...} per line. The file name is the system name.
Items a system did not answer count as empty output.
"""
import json, sys
from pathlib import Path

from score import ROOT, load, score


def main():
    config = json.loads((ROOT / "benchmark.json").read_text(encoding="utf-8"))
    items = load(ROOT / "private/test.jsonl") if (ROOT / "private/test.jsonl").exists() else []
    if not items:
        sys.exit("No items to score: the test set has no checked transcripts yet.")
    main_score = config["main_score"]
    rows = []
    for path in map(Path, sys.argv[1:]):
        preds = {p["id"]: p.get("output", "") for p in load(path)}
        overall = score(items, preds, config["language"])["all"]
        rows.append((overall[main_score], path.stem, overall["cer"], sum(1 for it in items if it["id"] not in preds)))
    print(f"| System | {main_score} | cer | missing |\n|---|---|---|---|")
    for value, name, cer, missing in sorted(rows):
        print(f"| {name} | {value:.3f} | {cer:.3f} | {missing} |")


if __name__ == "__main__":
    main()
