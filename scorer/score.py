"""Scorer for this speech-to-text benchmark.

python3 scorer/score.py --data data/v1/test.jsonl --predictions predictions.jsonl > scores.json

Error rates are pooled over items. Lower is better.
  cer  character error rate, ignoring spaces and punctuation (all languages)
  ser  syllable error rate (Tibetan, Burmese)
  wer  word error rate (languages written with spaces between words or syllables)
The language and the main score are read from benchmark.json.
Chinese needs `pip install opencc` so that Traditional and Simplified script are not counted as errors.
"""
import argparse, json, re, sys, unicodedata
from pathlib import Path

SCORER_VERSION = "0.2.0"
ROOT = Path(__file__).resolve().parent.parent
# Start of a Burmese syllable: a consonant that is not stacked or killed, or an independent sign.
BURMESE_BREAK = re.compile("((?<!\u1039)[\u1000-\u1021](?![\u103a\u1039])|[\u1023-\u102a\u103f\u104c-\u104f])")
UNITS = {"bo": ("cer", "ser"), "my": ("cer", "ser"), "th": ("cer",), "km": ("cer",), "ja": ("cer",), "zh": ("cer",),
         "si": ("cer", "wer"), "vi": ("cer", "wer"), "ko": ("cer", "wer")}


def clean(text, language):
    """NFC, one digit form, no punctuation or symbols. Spaces are kept."""
    text = unicodedata.normalize("NFC", str(text)).lower()
    if language == "zh":
        try:
            from opencc import OpenCC
        except ImportError:
            sys.exit("Chinese scoring needs OpenCC: pip install opencc")
        text = OpenCC("t2s").convert(text)
    if language == "bo":
        text = text.replace("\u0f0c", "\u0f0b").replace("\u0f0b", " ")
    out = []
    for c in text:
        kind = unicodedata.category(c)
        if kind == "Nd":
            out.append(str(unicodedata.digit(c)))
        elif kind == "Cf":  # zero-width space and joiners
            continue
        else:
            out.append(" " if kind[0] in "PSZC" else c)
    return "".join(out)


def units(text, language):
    text = clean(text, language)
    result = {"cer": "".join(text.split())}
    if language == "bo":
        result["ser"] = text.split()
    elif language == "my":
        result["ser"] = BURMESE_BREAK.sub(r" \1", text).split()
    elif language in ("si", "vi", "ko"):
        result["wer"] = text.split()
    return result


def distance(a, b):
    row = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        prev, row[0] = row[0], i
        for j, y in enumerate(b, 1):
            prev, row[j] = row[j], min(row[j] + 1, row[j - 1] + 1, prev + (x != y))
    return row[-1]


def load(path):
    with open(path, encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def score(items, predictions, language):
    names = UNITS[language]
    totals = {}
    for it in items:
        ref, hyp = units(it["target"], language), units(predictions.get(it["id"], ""), language)
        meta = it.get("metadata", {})
        keys = {"all"} | {f"{k}={meta[k]}" for k in ("subset", "audio_quality") if meta.get(k)}
        for key in keys:
            total = totals.setdefault(key, {n: [0, 0] for n in names})
            for n in names:
                total[n][0] += distance(ref[n], hyp[n])
                total[n][1] += len(ref[n])
    return {k: {n: e / max(length, 1) for n, (e, length) in v.items()} for k, v in totals.items()}


def main():
    config = json.loads((ROOT / "benchmark.json").read_text(encoding="utf-8"))
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--predictions", required=True)
    a = ap.parse_args()
    items = load(a.data)
    if not items:
        sys.exit("No items to score: the test set has no checked transcripts yet.")
    preds = {p["id"]: p.get("output", "") for p in load(a.predictions)}
    json.dump({"scorer_version": SCORER_VERSION, "language": config["language"], "main_score": config["main_score"], "items": len(items),
               "missing": sum(1 for it in items if it["id"] not in preds), "scores": score(items, preds, config["language"])},
              sys.stdout, indent=2, ensure_ascii=False)


if __name__ == "__main__":
    main()
