# Daniel conlang: corpus script

Code for Appendix B of "Daniel: A Sketch Grammar of an Initiation Register"
(CMSI 3801, Theories of Computer and Human Languages, Fall 2026).

Authors: Daniel Rowe, Daniel Ancheta, Pio Ong Ante

## What is here

| File | What it is |
| --- | --- |
| `lang.py` | Builds words from roots and vowel patterns, generates 5,000 sentences from the grammar fragment, counts word forms and phonemes, fits the rank-frequency slope, and trains a small byte-pair encoding tokenizer |
| `output.txt` | The exact output of one run, for reference |

## How to run

```
python3 lang.py
```

It needs Python 3 and nothing else. The random seed is fixed (3801), so every
run prints the same numbers.

## What the output shows

| Line in the output | Where it is used in the report |
| --- | --- |
| `sentences ... tokens ... types ... mean len` | Corpus size (Statistical profile) |
| `top 15` | The ten most frequent forms and their shares |
| `zipf slope` | Slope of log frequency against log rank |
| `mean phonemes per word form` | Frequent words are short (law of abbreviation) |
| `phonemes`, `consonant share` | The d, n, l and dental/alveolar shares |
| `D-N-L noun forms share` | Share of the corpus taken by the name |
| `first 20 merges` | Order in which the tokenizer learns pieces |
| `tokenization (60 merges)` | The 18-word example sentence split into 27 tokens |

## Notes

The root weights in `lang.py` are set by hand to fall off roughly as one over
rank, so the corpus is a model of the language, not a field recording.
