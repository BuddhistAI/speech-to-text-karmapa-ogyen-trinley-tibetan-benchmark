"""Copy a finished transcriber sheet into private/transcripts.tsv, which git ignores. Needs `pip install openpyxl`.

python3 scripts/import_sheet.py "Transcriber sheet - filled.xlsx"

Checked clips get keep = y, Unusable clips get keep = n. Changes nothing and lists the problems if a clip has
another status, no transcript, or a [?] mark. `setting` and `audio_quality` stay as they are.
"""
import csv, sys
from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parent.parent
BLANK, TSV = ROOT / "review/transcripts.tsv", ROOT / "private/transcripts.tsv"


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    table = list(load_workbook(sys.argv[1], data_only=True)["Clips"].iter_rows(values_only=True))
    sheet = {r[0]: dict(zip(table[0], r)) for r in table[1:] if r[0]}
    with open(TSV if TSV.exists() else BLANK, encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f, delimiter="\t", quoting=csv.QUOTE_NONE)
        fields, rows = reader.fieldnames, list(reader)
    errors = [f"{i}: in the sheet but not in transcripts.tsv" for i in sheet if i not in {r["id"] for r in rows}]
    kept = 0
    for row in rows:
        s = sheet.get(row["id"])
        if s is None:
            errors.append(f"{row['id']}: not in the sheet")
            continue
        if s["Status"] == "Unusable":
            row["keep"], row["transcript"] = "n", ""
            continue
        text = " ".join(str(s["Final transcript, if corrected"] or s["Transcript (Tibetan)"] or "").split())
        if s["Status"] != "Checked":
            errors.append(f"{row['id']}: status is {s['Status']}, not Checked")
        elif not text:
            errors.append(f"{row['id']}: no transcript")
        elif "[?]" in text:
            errors.append(f"{row['id']}: resolve the [?] mark or set the clip to Unusable")
        row["keep"], row["transcript"] = "y", text
        kept += 1
    if errors:
        sys.exit("\n".join(errors))
    lines = ["\t".join(fields)] + ["\t".join(r[k] or "" for k in fields) for r in rows]
    TSV.parent.mkdir(exist_ok=True)
    TSV.write_text("\n".join(lines) + "\n", encoding="utf-8", newline="\n")
    print(f"{kept} clips to keep, {len(rows) - kept} unusable")


if __name__ == "__main__":
    main()
