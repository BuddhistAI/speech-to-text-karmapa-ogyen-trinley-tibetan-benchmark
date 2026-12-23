---
pretty_name: Speech to text, the 17th Karmapa Ogyen Trinley Dorje (Tibetan)
license: mit
language:
- bo
tags:
- buddhism
- benchmark
- speech
size_categories:
- n<1K
configs:
- config_name: default
  data_files:
  - split: test
    path: data/v1/test.jsonl
---

# Speech to text, the 17th Karmapa Ogyen Trinley Dorje (Tibetan) benchmark

**Version:** 0.1.0 · **Maturity:** Example · **Task:** speech-to-text · **Scorer:** `scorer/score.py` 0.2.0

This benchmark measures how well a model writes down the Tibetan speech of one teacher, the 17th Karmapa Ogyen Trinley Dorje.
It is **not ready to use**: 40 clips are cut, but nothing is transcribed.

## Data

- `review/sources.jsonl`: 60 videos (54.0 hours). 40 have a clip (`status`: "clip chosen"). The other 20 are candidates.
- `review/clips.jsonl`: 40 clips, 22 to 29 seconds each, 16.9 minutes in total, one per video.
- `review/transcripts.tsv`: blank template, one row per clip. No transcripts yet.
- `Transcriber sheet.xlsx`: the same clips in a spreadsheet, with links to the audio and transcription rules.
- `data/v1/test.jsonl`: empty on purpose. The answers are kept private.
- `audio/`: the 40 clips, 16 kHz mono FLAC. `python3 scripts/get_audio.py` can rebuild a missing clip from YouTube.

## Coverage

| Period | Clips | Topic | Clips |
|---|---|---|---|
| 2010-12 | 6 | path & text commentary | 9 |
| 2013-15 | 7 | general advice | 7 |
| 2016-18 | 7 | practice instruction | 7 |
| 2019-21 | 6 | philosophy | 6 |
| 2022-24 | 7 | mind training & compassion | 6 |
| 2025-26 | 7 | history & biography | 5 |

This first set is made to find the best system overall. Results for one topic or period use only a few clips, so read them as indications.

How the clips were chosen: one passage per talk, starting and ending in a pause. A script compared the voice with other talks by the Karmapa (`voice_similarity` is the lowest value in the clip) and looked for Tibetan.

Limits:

- **No person has listened to the clips yet.**
- Topics come from video titles, not from what is said in the clip.
- When `date_basis` is "upload date", the talk may be older than the date shown.
- No clip was chosen from a question and answer session, and all clips come from one channel.

The long-term target is about 150 kept clips (50 minutes). Next, add questions and answers, other channels and poor audio.

## Sources

Videos with a clip come from the Karmapa's own channel.
The candidates were found by searching YouTube on 23 December 2026 and filtering titles and channel names by script. Nobody has watched them yet, so some may contain another speaker, chanting, a translation or another language.
The videos belong to their publishers and do not state an open license. See [License and credit](#license-and-credit) before you reuse the audio.

### With a clip

| Video | Channel | Title | Minutes | Subtitles |
|---|---|---|---|---|
| [Z_Le-ETmbKY](https://www.youtube.com/watch?v=Z_Le-ETmbKY) | Karmapa | His Holiness Karmapa - Talk for Dharma Centers in Europe - Tibetan Version | 23 |  |
| [NAAlU9y1I1s](https://www.youtube.com/watch?v=NAAlU9y1I1s) | Karmapa | His Holiness Karmapa - Mahamudra Teaching  - Tibetan Version Part 2 of 4 | 22 |  |
| [-k8YifJMpDc](https://www.youtube.com/watch?v=-k8YifJMpDc) | Karmapa | HH Karmapa teaching on Pure Realms - Tibetan - Session 1 of 4 | 53 |  |
| [4YyCq5XYQFk](https://www.youtube.com/watch?v=4YyCq5XYQFk) | Karmapa | བཀའ་བརྒྱུད་དགུན་ཆོས་སྐབས་༡༦   དཔལ་༸རྒྱལ་དབང་ཀརྨ་པ་མཆོག་ནས་ཁྲིད་ཐུང་བརྒྱ་རྩའི་བཀའ་ཁྲིད་ 2/1 | 57 |  |
| [H3BnqWfi8Fw](https://www.youtube.com/watch?v=H3BnqWfi8Fw) | Karmapa | ྈྈཀརྨ་པ་མཆོག་གི་གསུངས་ཆོས་ 1 of 4 | 42 |  |
| [q3hqTB_Hb8Y](https://www.youtube.com/watch?v=q3hqTB_Hb8Y) | Karmapa | 17th Gyalwang Karmapa Meets Students at Central Tibetan University in Sarnath | 31 |  |
| [uaqMQcT2Afs](https://www.youtube.com/watch?v=uaqMQcT2Afs) | Karmapa | ཁྲིད་ཐུང་བརྒྱ་རྩ། ( བོད་སྐད་ ) 1/9 | 74 |  |
| [BeahQsqIpEE](https://www.youtube.com/watch?v=BeahQsqIpEE) | Karmapa | Arya Keshma Teaching - Tibetan - Part 1 / 11 | 97 |  |
| [N-JLRMGEGAE](https://www.youtube.com/watch?v=N-JLRMGEGAE) | Karmapa | བཀའ་བརྒྱུད་དགུན་ཆོས་སྐབས་༡༨  དཔལ་༸རྒྱལ་དབང་ཀརྨ་པ་མཆོག་ནས་ཁྲིད་ཐུང་བརྒྱ་རྩའི་བཀའ་ཁྲིད་ 1/9 | 46 |  |
| [JLOR3xhEA-k](https://www.youtube.com/watch?v=JLOR3xhEA-k) | Karmapa | Visits America’s Second Largest Tibetan Community in Minneapolis | 66 |  |
| [xpIpMB8p8bU](https://www.youtube.com/watch?v=xpIpMB8p8bU) | Karmapa | བློ་སྦྱོང་ཆིག་ལབ་རིང་མོའི་བཀའ་ཁྲིད།  1/4 | 23 |  |
| [957nDH0GDtg](https://www.youtube.com/watch?v=957nDH0GDtg) | Karmapa | རྫོང་སར་བཤད་གྲྭ་ཆོས་ཀྱི་བློ་གྲོས་ལ་སྩལ་བའི་བཀའ་སློབ། ༢༠༡༦/༡༡/༢༠ | 44 |  |
| [Kmrsn0A54Rk](https://www.youtube.com/watch?v=Kmrsn0A54Rk) | Karmapa | བདེ་བྱེད་མའི་དགུན་ཆོས་ཐེང་བཞི་པ།  དྭགས་པོའི་ཐར་རྒྱན་  1/6 | 31 |  |
| [la2pK8d0LII](https://www.youtube.com/watch?v=la2pK8d0LII) | Karmapa | History of Ordained Nuns in the Tibetan Buddhist Tradition: The Karmapa Relates | 16 |  |
| [FHaw3TlRE9Q](https://www.youtube.com/watch?v=FHaw3TlRE9Q) | Karmapa | བྱམས་བརྩེའི་ནུས་སྟོབས། 1/4 | 48 |  |
| [iqz3oL1DEB4](https://www.youtube.com/watch?v=iqz3oL1DEB4) | Karmapa | ༧རྒྱལ་དབང་ཀརྨ་པ་མཆོག་ནས་བཀའ་བརྒྱུད་སྨོན་ལམ་ཐེངས་སོ་དྲུག་པར་སྩལ་བའི་བཀའ་སློབ། | 35 |  |
| [hJYNsOMOKOc](https://www.youtube.com/watch?v=hJYNsOMOKOc) | Karmapa | བཀའ་བརྒྱུད་སྨོན་ལམ་ཆེན་མོ་ཐེངས་སོ་བདུན་པར་དཔལ་༧རྒྱལ་དབང་ཀརྨ་པ་མཆོག་ནས་སྩལ་བའི་དམིགས་བསལ་བཀ | 21 |  |
| [Q-skZx5_Vv0](https://www.youtube.com/watch?v=Q-skZx5_Vv0) | Karmapa | འཕགས་མ་བདེ་བྱེད་མའི་དགུན་ཆོས་ཐེངས་དྲུག་པ། ༧རྒྱལ་དབང་༧ཀརྨ་པའི་གསུང་ཆོས། དྭགས་པོ་ཐར་རྒྱན། ཉི | 31 |  |
| [1iB0TX-sgIA](https://www.youtube.com/watch?v=1iB0TX-sgIA) | Karmapa | བདེ་བྱེད་མའི་དཔྱིད་ཆོས་ཉིན་དང་པོ། | 73 |  |
| [b0q0VwhpIPs](https://www.youtube.com/watch?v=b0q0VwhpIPs) | Karmapa | མར་རྔོག་དབྱར་ཆོས། • གསང་སྔགས་ཀྱི་བྱུང་བ། ཉིན་དང་པོ། | 90 |  |
| [2eHNYuQvZP4](https://www.youtube.com/watch?v=2eHNYuQvZP4) | Karmapa | ཉིན་དང་པོ། • སེམས་ཙམ་སུམ་ཅུ་པའི་གསུང་ཆོས། བཀའ་ཆོས་སྩོལ་མཁན། ༧རྒྱལ་དབང་ཀརྨ་པ་བཅུ་བདུན་པ་ཆེན | 111 |  |
| [Mwg3vGh-80M](https://www.youtube.com/watch?v=Mwg3vGh-80M) | Karmapa | ཉིན་གསུམ་པ། • སེམས་ཙམ་སུམ་ཅུ་པའི་གསུང་ཆོས། བཀའ་ཆོས་སྩོལ་མཁན། ༧རྒྱལ་དབང་ཀརྨ་པ་བཅུ་བདུན་པ་ཆེ | 116 |  |
| [gHGmMq-aFP0](https://www.youtube.com/watch?v=gHGmMq-aFP0) | Karmapa | ཆོས་རྗེ་རང་བྱུང་རྡོ་རྗེའི་རྣམ་ཐར་ངོ་སྤྲོད། | 56 |  |
| [wF-7QhfCdrg](https://www.youtube.com/watch?v=wF-7QhfCdrg) | Karmapa | བཀའ་བརྒྱུད་དགུན་ཆོས་གསུང་ཆོས། རྗེ་མི་བསྐྱོད་རྡོ་རྗེའི་ཁྲིད་ཐུང་བརྒྱ་རྩ། ཉིན་དང་པོ། | 61 |  |
| [f0T287XkyTw](https://www.youtube.com/watch?v=f0T287XkyTw) | Karmapa | བླ་མ་ལྔ་བཅུ་པའི་བཀའ་ཁྲིད། • འཕགས་མ་བདེ་བྱེད་མའི་དཔྱིད་ཆོས། 2024 • ཉིན་དང་པོ། | 56 |  |
| [XONeqeNRwHo](https://www.youtube.com/watch?v=XONeqeNRwHo) | Karmapa | རྒྱལ་དབང་མཆོག་གི་བཀའ་སློབ། • བཀའ་བརྒྱུད་སྨོན་ལམ་ཆེན་མོ་ཐེངས་སོ་དགུ་པ། | 30 |  |
| [VGXcpHfswNY](https://www.youtube.com/watch?v=VGXcpHfswNY) | Karmapa | བླ་མ་ལྔ་བཅུ་པའི་བཀའ་ཁྲིད། འཕགས་མ་བདེ་བྱེད་མའི་དབྱིད་ཆོས། ༢༠༢༥ • 5 | 43 |  |
| [eJGBt5OQXwU](https://www.youtube.com/watch?v=eJGBt5OQXwU) | Karmapa | 2025   མར་རྔོག་དབྱར་ཆོས། ཉིན་དགུ་པ། | 67 |  |
| [zhw2nZ-OUZU](https://www.youtube.com/watch?v=zhw2nZ-OUZU) | Karmapa | དཔལ་ལྡན་དུས་གསུམ་མཁྱེན་པའི་ཚོགས་ཆོས།༧རྒྱལ་དབང་བཅུ་བདུན་པ། • ཉིན་དང་པོ། | 43 |  |
| [57hUJTfaHuw](https://www.youtube.com/watch?v=57hUJTfaHuw) | Karmapa | རྗེ་དུས་གསུམ་མཁྱེན་པའི་རྣམ་བཞི་རྒྱུད་གྲོལ་གྱི་ངོ་སྤྲོད། | 79 |  |
| [tnwJ-BF9PSU](https://www.youtube.com/watch?v=tnwJ-BF9PSU) | Karmapa | His Holiness Karmapa Teaching on Compassion - Part 4 of 4 | 67 |  |
| [GfSB1QBTDUI](https://www.youtube.com/watch?v=GfSB1QBTDUI) | Karmapa | Teaching on Compassion. 30th June, 2013. | 57 |  |
| [sgumQ8DL9cA](https://www.youtube.com/watch?v=sgumQ8DL9cA) | Karmapa | Karmapa Advocates Understanding Emptiness As a Means to Compassion | 96 |  |
| [rlTYuIj715g](https://www.youtube.com/watch?v=rlTYuIj715g) | Karmapa | Love and Compassion | 67 |  |
| [rxNnEziAEIU](https://www.youtube.com/watch?v=rxNnEziAEIU) | Karmapa | Eight Verses for Training the Mind | 160 |  |
| [S7I3Sbmuc6I](https://www.youtube.com/watch?v=S7I3Sbmuc6I) | Karmapa | གསུང་ཆོས་དྲ་ལམ་ཐད་གཏོང་། ཉིན་གཉིས་པ། | 40 |  |
| [-O3IcE1pfRc](https://www.youtube.com/watch?v=-O3IcE1pfRc) | Karmapa | ཉིན་གསུམ་པ།  སེམས་ཙམ་སུམ་ཅུ་པའི་གསུང་ཆོས་ - ༢༠༢༣ | 97 |  |
| [cITMno3tAbI](https://www.youtube.com/watch?v=cITMno3tAbI) | Karmapa | ཉིན་ལྔ་པ། སེམས་ཙམ་སུམ་ཅུ་པའི་གསུང་ཆོས། ༢༠༢༣ | 87 |  |
| [_kZXxStkpBw](https://www.youtube.com/watch?v=_kZXxStkpBw) | Karmapa | དྭགས་པོ་བཀའ་བརྒྱུད་དང་། རྗེ་སྒམ་པོ་པའི་མཛད་ཆེན་ངོ་སྤྲོད། | 35 |  |
| [z0q_MQW_dz8](https://www.youtube.com/watch?v=z0q_MQW_dz8) | Karmapa | བླ་མ་ཞང་གི་གསུང་དྭགས་པོའི་ཆོས་བཞིའི་ངོ་སྤྲོད། • ཉིན་དང་པོ། | 53 |  |

### Candidates

| Video | Channel | Title | Minutes | Subtitles |
|---|---|---|---|---|
| [usZwUOEC0E8](https://www.youtube.com/watch?v=usZwUOEC0E8) | VOA Tibetan | རྒྱལ་བ་ཀརྨ་པ་མཆོག་ལ་བཅར་འདྲི། | 41 |  |
| [WLLdnlTK4mM](https://www.youtube.com/watch?v=WLLdnlTK4mM) | Narrate~Our Stories | དད་ལྡན་ཁྲི་ཚོ་བརྒལ་བར་ཚེ་དཔག་མེད་རྩ་གསུམ་དྲིལ་སྒྲུབ་ཀྱི་བཀའ་དབང་། // #Karmapa: Long-Life E | 60 |  |
| [MXdf9fDyQI0](https://www.youtube.com/watch?v=MXdf9fDyQI0) | kunga lhasa | ༧སྐུའི་གྱ་སྟོན་མཛད་སྒོར་རྒྱལ་བ་ཀརྨ་པ་རིན་པོ་ཆེ་མཆོག་ནས་རྩལ་བའི་བཀའ་སློབ། | 9 |  |
| [uPGiCQdm5ic](https://www.youtube.com/watch?v=uPGiCQdm5ic) | Karmapa | བཤད་སྒྲུབ་བསྟན་པ་གོང་སྤེལ་གྱི་ལྷན་ཚོགས། 17th May, 2013 | 24 |  |
| [KSMIQgOroHM](https://www.youtube.com/watch?v=KSMIQgOroHM) | Tsering Dorjee (Tsering Bawa) | ༧་དཔལ་རྒྱལ་དབང་ཀརྨ་པ་ཨོ་རྒྱན་འཕྲིན་ལས་རྡོ་རྗེ་མཆོག་ནས་བཀའ་སློབ་བཀའ་དྲིན་སྩལ་པ HH Karmapa S | 9 |  |
| [O-ZH9-ZEKxw](https://www.youtube.com/watch?v=O-ZH9-ZEKxw) | RFATibetan | རྒྱལ་དབང་ཀརྨ་པ་ཨོ་རྒྱན་འཕྲིན་ལས་རྡོ་རྗེ་མཆོག་དགུང་གྲངས་ ༣༦ ལ་ཕེབས་པའི་འཁྲུངས་སྐར་གྱི་དུས་ཆ | 25 |  |
| [G7IX4SkUrIQ](https://www.youtube.com/watch?v=G7IX4SkUrIQ) | ཁ་བ་གངས་ཅན་པ། KHAWA GANG CHENPA💪 | ཁོང་གིས་དཔལ་༸རྒྱལ་དབང་ཀརྨ་པ་ཨོ་རྒྱན་འཕྲིན་ལས་རྡོ་རྗེ་མཆོག་དང་འབྲེལ་གནས་དོན་གལ་ཆེན་ཞིག་བཤད་ | 8 |  |
| [mDvpy5vWoMY](https://www.youtube.com/watch?v=mDvpy5vWoMY) | VOA Tibetan | རྒྱལ་བ་ཀརྨ་པའི་ཇར་མན་ནང་གི་མཛད་འཕྲིན། | 10 |  |
| [Pt3mYU9GFGY](https://www.youtube.com/watch?v=Pt3mYU9GFGY) | Karmapa | ཉིན་བཞི་པ། • སེམས་ཙམ་སུམ་ཅུ་པའི་གསུང་ཆོས། བཀའ་ཆོས་སྩོལ་མཁན། ༧རྒྱལ་དབང་ཀརྨ་པ་བཅུ་བདུན་པ་ཆེན | 104 |  |
| [FnWX6EOavBQ](https://www.youtube.com/watch?v=FnWX6EOavBQ) | Esukhia Dralam | བོད་ཀྱི་སྐད་ཡིག་ཚོགས་འདུ།       རྒྱལ་དབང་ཀརྨ་པའི་གསུང་སྒྱུར་ཀརྨ་ཆོས་འཕེལ། | 5 |  |
| [8Bek4vi9fds](https://www.youtube.com/watch?v=8Bek4vi9fds) | Kunga Dorji | New Gyalwang H.H. Karmapa talk 2020 རྒྱལ་དབང་ཀརྨ་པའི་གསུང་གསར་པ། | 15 |  |
| [YaNpVRWqAVU](https://www.youtube.com/watch?v=YaNpVRWqAVU) | Diamond Way Buddhism | What is Buddhist meditation? ► H.H. 17th Karmapa on how to meditate | 12 |  |
| [H4McsslrHbE](https://www.youtube.com/watch?v=H4McsslrHbE) | Ballistic Video | The 17th karmapa, Ogyen Trinley Dorje / First UK Visit 2017 | 25 |  |
| [J46yt1qU4b8](https://www.youtube.com/watch?v=J46yt1qU4b8) | Karmapa | karmapa teaching cause and effect | 22 |  |
| [KyGQobqFQe4](https://www.youtube.com/watch?v=KyGQobqFQe4) | Tibet Post International | Gyalwang Karmapa bestows empowerment (Wang) to thousands of people in Bhutan | 15 |  |
| [PfvNZk36A54](https://www.youtube.com/watch?v=PfvNZk36A54) | Karmapa | His Holiness Karmapa teaching during Karmapa 900 - Delhi; Tibetan & English  Part 1 of 2 | 107 |  |
| [dcQgheG2jvY](https://www.youtube.com/watch?v=dcQgheG2jvY) | Karmapa | The Torch of Certainty, a teaching by the 17th Gyalwang Karmapa, Tibetan and English 1/4 | 88 |  |
| [QIfs44uHmHI](https://www.youtube.com/watch?v=QIfs44uHmHI) | PATH OF SUPREME  TEACHING ཡང་དག་པའི་ལམ་སྟོན། | H.H the 17th Gyalwang Karmapa Ogyen Trinley Dorje at Nyidey Monastery Bhutan 🇧🇹  | 87 |  |
| [d-R8n00Qyok](https://www.youtube.com/watch?v=d-R8n00Qyok) | Unfiltered Dalai Lama | Gyalwa Karmapa’s Full Public Teaching in Bhutan / Organ Thinley Dorje  | 89 |  |
| [0fMgh8XWd5E](https://www.youtube.com/watch?v=0fMgh8XWd5E) | Karmapa | The Torch of Certainty, a teaching by the 17th Gyalwang Karmapa, Tibetan and English 3/4 | 114 |  |

## Transcribe and check

1. Download this repo with its `audio/` folder, so that the Play links in the sheet work.
2. Agree on the transcription rules in the first tab of `Transcriber sheet.xlsx`. They are proposals.
3. Save a copy named `Transcriber sheet - filled.xlsx` in this folder. Git ignores files with names like this.
4. A fluent Tibetan speaker types what is said. Keep repeated words. Do not correct the grammar. Do not start from a machine transcript: this favors the system that made it.
5. A second person checks every clip and sets the status to Checked, or to Unusable if another person speaks, it is recitation, or it is not clear.
6. Run:

```bash
pip install openpyxl
python3 scripts/import_sheet.py "Transcriber sheet - filled.xlsx"
python3 scripts/build_test.py
python3 scripts/check.py
```

The scripts write the answers to `private/`, which git ignores.

**The transcripts are not published while this test is in use.** If they were public, a system could learn them and its score would mean less. Never commit them here. `scripts/check.py` fails if a public file contains answers.

## Create the benchmark on the BuddhistAI platform

`python3 scripts/make_upload.py` writes `inputs.jsonl`, `ground_truth.jsonl` (private) and `media.zip` in `dist/`. Upload them and choose the scorer `cer` with `{"language": "bo"}`.

## Compare systems

```bash
python3 scorer/score.py --data private/test.jsonl --predictions predictions.jsonl > scores.json
python3 scorer/compare.py systems/*.jsonl
```

`predictions.jsonl` has one line per item: `{"id": ..., "output": ...}`. Lower error rates are better. The main score is `ser`.

## License and credit

MIT for the code and lists in this repo. **The MIT license does not cover the audio.** The clips in `audio/` are short excerpts from public videos, shared here to test speech-to-text systems. The rights stay with their owners. If you own the rights to a clip and want it removed, open an issue in this repo. Transcribers and reviewers: none yet.
