"""Rebuild audio/<id>.flac from review/clips.jsonl. Needs yt-dlp and ffmpeg.

Clips that are already in audio/ are kept. The audio belongs to the people who made the videos.
"""
import json, subprocess, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
clips = [json.loads(l) for l in (ROOT / "review/clips.jsonl").read_text(encoding="utf-8").splitlines() if l.strip()]
(ROOT / "audio").mkdir(exist_ok=True)
failed = []
for video in sorted({c["video"] for c in clips}):
    todo = [c for c in clips if c["video"] == video and not (ROOT / "audio" / f"{c['id']}.flac").exists()]
    if not todo:
        continue
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["yt-dlp", "-q", "--no-playlist", "-f", "bestaudio", "-o", f"{tmp}/source.%(ext)s", f"https://www.youtube.com/watch?v={video}"])
        source = next(Path(tmp).glob("source.*"), None)
        if source is None:
            failed.append(video)
            continue
        for c in todo:
            subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", str(c["start"]), "-to", str(c["end"]), "-i", str(source),
                            "-ac", "1", "-ar", "16000", str(ROOT / "audio" / f"{c['id']}.flac")], check=True)
if failed:
    raise SystemExit("could not download: " + ", ".join(failed))
