# SentimentChord MIT-harvest data pack — provenance manifest

**Pack:** `sentimentchord-datapack` v1.0.0 · **Built:** 2026-12-13T21:50:43Z · **Builder:** Jarvis (Chair), from local clones verified at harvest

## What ships

| File | Bytes | SHA256 |
|---|---:|---|
| `sentimentchord-datapack.json` | 983,299 (gzip ≈153,183) | `e02595e0e437d5c93398f4288ca83ed0de83886aa61bcf3399f50c074e4b0fe4` |
| `sentimentchord-datapack.js` | 738,491 | `42baaa53296f20486545142ccb41033b1352f40b25a6d069e679be1cabc0c0b2` |
| `build_datapack.py` | — | `6bfc951230f61e8696d4692eac65f3ff54c582596c47db06f5b0b0e74e2e689e` |

JS form assigns `window.SENTIMENTCHORD_DATAPACK` (loads with a plain `<script>` tag — no module/bundler).

## Contents (counts verified in the built pack)

- **progressions: 131** — AHM-EmoChord 88 + chordz 43, each with `degrees[]`, `mood[]`.
  AHM entries also carry the single categorical `emotion`; chordz entries carry `keyMode`.
- **mood_templates: 10** (tryad) — degree-sequence templates per mood id (pop 11, sad 10, happy 8,
  epic 8, jazz 9, rnb 7, dreamy 6, lofi 6, cinematic 6, random 0), plus `scales`,
  `defaultExtension`, `secondaryProb`, `borrowedProb`, `cadenceProb` where present in source.
- **moodtag_va: 56** (Music2Emotion/Jamendo) — measured Jamendo mood-tag Valence/Arousal on 1..9,
  shipped raw plus normalized `(x-1)/8` → 0..1. **No Dominance axis exists in this source.**
- **goemotions_word_stats: 6,394 words** — distilled per-word smoothed log-odds per GoEmotions label
  (train+validation, 48,836 rows; test split held out, not used). Words kept if total ≥5 occurrences
  and |log-odds| ≥ 0.8. Tokenization: lowercase `[a-z']+`, length ≥3, stopword list in `build_datapack.py`.
  **No raw comment text ships.**
- **emotion_centroids: 34 labels** on SentimentChord's 0..1 V/A/D convention.
  ⚠ V/A for GoEmotions/AHM labels and **all D values are SentimentChord-side heuristics**, not measured
  outputs (flagged `_heuristic_note` in the pack). Use them as expansion priors to be validated, not as ground truth.

Label order for GoEmotions ids (from HF datasets-server features, verified at harvest):
`admiration, amusement, anger, annoyance, approval, caring, confusion, curiosity, desire,
disappointment, disapproval, disgust, embarrassment, excitement, fear, gratitude, grief, joy,
love, nervousness, optimism, pride, realization, relief, remorse, sadness, surprise, neutral`.

## Sources (LICENSE re-read at harvest, 2026-12-13)

| Source | Repo / dataset | Commit / version | Licence (verified) | Source-file SHA256 (prefix) | Bytes |
|---|---|---|---|---|---:|
| AHM-EmoChord | github.com/JinlanZhao/AHM-EmoChord | `07615c3b769acd11322bca32028e40e818f34f09` | MIT © 2026 JinlanZhao | `273e1b96c31c158a…` (`emotion_tags.csv`) | 2,178 |
| chordz | github.com/mymindwentblvnk/chordz | `b5a2aef6fc000c7f462004e822959132cc5b9c20` | MIT © 2026 Michael Eichenseer | `46cd15bea8289cf0…` (`chord-data.js`) | 18,284 |
| tryad | github.com/ryanpolasky/tryad | `6d337d0abca0eaf04f7658c146c9fb4c91e048da` | MIT © 2026 Ryan Polasky | `3c85ed92359cdf10…` (`src/lib/theory.ts`) | 35,732 |
| Music2Emotion | github.com/AMAAI-Lab/Music2Emotion | `c5f7984f78d9928b841f25bd05a47377c12c58ca` | MIT © 2025 AMAAI Lab | `dc1e7c445eb156a4…` (`moodtag_va_scores.csv`) | 988 |
| GoEmotions (simplified) | huggingface.co/datasets/google-research-datasets/go_emotions | HF `lastModified 2024-01-04` (card), `license: apache-2.0` in README front-matter | Apache-2.0 | train `b7d74279616ae7c9…` (2,767,678 B) · val `d46ad5633c4fa418…` (350,063 B) · test `fd0953e535ba2569…` (346,630 B, held out) | — |

Full source SHA256s are reproducible from `build_datapack.py` output; prefixes above are the harvest record.

## Excluded on licence grounds (do NOT fold in without permission)

- **chordex** (guillaumekuc/chordex) — no LICENSE; highest-value lead. Ask author first.
- **Chord-Progression-Generator-API** (gauthammk) — no licence; Hooktheory/Spotify provenance also unclear.
- **emotion-chord** (colespen) — `private: true`, no licence.
- **NRC VAD / Warriner / ANEW word tables** — research-only / CC BY-NC-ND upstream; not MIT-clean.
- **ChordCraft HF ONNX weights**, **HookTheory**, **SheetSage/Hooktheory data**, NC-SA ChoCo partitions,
  MERT-family music models (CC BY-NC) — excluded for the same reason; see research brief.

## Redistribution note

This pack is MIT/Apache-2.0 redistributable **as distilled data** provided source copyright notices are
retained (see `NOTICE` below). The GoEmotions-derived statistics are new derived works under Apache-2.0
terms with no raw text carried over. Centroid heuristics are SentimentChord's own and carry no source claim.

## NOTICE (retain with redistribution)

```
SentimentChord data pack v1.0.0 includes material derived from:
- AHM-EmoChord by JinlanZhao — MIT License (Copyright (c) 2026 JinlanZhao)
- chordz by Michael Eichenseer — MIT License (Copyright (c) 2026 Michael Eichenseer)
- tryad by Ryan Polasky — MIT License (Copyright (c) 2026 Ryan Polasky)
- Music2Emotion (AMAAI Lab) — MIT License (Copyright (c) 2025 The Audio, Music, and AI (AMAAI) Lab)
- GoEmotions dataset by Google Research (via Hugging Face mirror) — Apache License 2.0
Full licence texts are in each upstream repository. This pack ships distilled/transformed data only.
```
