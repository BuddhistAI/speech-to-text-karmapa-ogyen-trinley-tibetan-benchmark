# Changelog

## 0.1.0 (unreleased)

- List of candidate videos, found and filtered by script.
- Scorer 0.2.0 and a script to compare systems.
- 40 clips from 40 more videos, moved here from `BuddhistAI/speech-to-text-tibetan-karmapa`. `earlier_id` in `review/clips.jsonl` gives the old clip numbers.
- The audio of the 40 clips is in `audio/`.
- Transcriber sheet, and scripts to import it and to make the platform upload files.
- Answers stay private: the scripts write them to `private/`, which git ignores, and `scripts/check.py` fails if a public file contains them.
- No transcripts yet.
