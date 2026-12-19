# FCC Ham Technician Course

Short lessons and an Anki deck for passing the FCC Amateur Radio **Technician** exam, built from the official 2026–2030 question pool.

## 👉 [Open the course website](https://zakju.github.io/fcc-ham-technician-course/)

All ten lessons, with diagrams, search and self-check questions: **[zakju.github.io/fcc-ham-technician-course](https://zakju.github.io/fcc-ham-technician-course/)**

## How to study

1. **Read a lesson** on the website (5–10 minutes).
2. **Study the matching section** of the Anki deck until its cards are no longer new.
3. **Take practice exams** from about day 10 and log the scores in [practice-log/](practice-log/README.md).
4. **Book the exam** once the [ready criteria](docs/methodology.md#ready-criteria) are met.

The full study plan and Anki settings are in [docs/methodology.md](docs/methodology.md).

## Goal

1. **Pass the Technician exam:** at least 26 of 35 correct ([exam numbers](docs/methodology.md#the-exam-in-numbers)).
2. **Spend as little study time as possible** getting there.
3. **Keep the concepts that stay useful after the exam:** Ohm's law, RF and electrical safety, how repeaters and antennas work, and what is allowed on the air.

## Measuring results

| Goal | Measure | Result |
|---|---|---|
| Pass | Final exam score, and whether the ready criteria predicted it | Not recorded |
| Little time | Total study time and days from first card to ready (Anki stats) | Not recorded |
| Readiness | Practice-exam scores over time, by subelement ([practice-log/](practice-log/README.md)) | Not recorded |
| Lasting concepts | Core card retention (Anki stats, `tag:core`) 3 and 12 months after the exam | Not recorded |

## Get the deck

```sh
pip install -r build/requirements.txt
python build/build_deck.py       # → dist/ham-technician.apkg
```

Import the `.apkg` into Anki. Importing a newer build keeps the review history. Details, including the optional pool diagrams, are in [build/README.md](build/README.md).

## What's in the repository

| Folder | Contents |
|---|---|
| [lessons/](lessons/README.md) | The lessons the website is built from |
| [cards/](cards/) | The deck's hand-written cards, one file per subject |
| [pool/](pool/README.md) | The official question pool, verbatim |
| [practice-log/](practice-log/README.md) | Practice-exam scores and misses |
| [docs/](docs/) | [Methodology](docs/methodology.md), [sources](docs/sources.md), [AI use](docs/ai-use.md) |
| [build/](build/README.md) | Deck and website build |

*Study aid only, not legal advice. 47 CFR Part 97 is authoritative.*
