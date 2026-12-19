# FCC Ham Technician Anki

An Anki deck for the FCC Amateur Radio **Technician** exam (Element 2), built from the official 2026–2030 NCVEC question pool ([sources](docs/sources.md)).

**Read the lessons as a website: [zakju.github.io/fcc-ham-technician-course](https://zakju.github.io/fcc-ham-technician-course/)**, with search, dark mode and clickable self-checks. (How the site is built, and how to show this link under **About** on the repository page: [build/README.md](build/README.md#website).)

## Goal

1. **Pass the Technician exam:** at least 26 of 35 correct ([exam numbers](docs/methodology.md#the-exam-in-numbers)).
2. **Spend as little study time as possible** getting there.
3. **Keep the concepts that stay useful after the exam:** Ohm's law, RF and electrical safety, how repeaters and antennas work, and what is allowed on the air.

## Evaluating the course

The course works if it meets all three goals. Each is checked with a number:

| Goal | Measure | Where it's recorded | Result |
|---|---|---|---|
| Pass | Final exam score, and whether the [ready criteria](docs/methodology.md#ready-criteria) predicted it | This table | Not recorded |
| Little time | Total study time and days from first card to ready (Anki stats) | This table | Not recorded |
| Readiness | Practice-exam scores over time, by subelement | [practice-log/](practice-log/) | Not recorded |
| Lasting concepts | Core card retention (Anki stats, `tag:core`) 3 and 12 months after the exam | This table | Not recorded |

## How it works

Every exam question comes word for word from the public pool, so the deck has two layers:

- **Core:** hand-written cards for the concepts, rules and formulas worth keeping for life. Each lists the pool questions it explains.
- **Pool:** the official questions, with the answer options scrambled so the answer is learned, not the letter. Questions that another question already answers are left out.

The deck is split into small sections, one per pool topic. In each section the Core cards come first, so its Pool cards go fast. After the exam, Pool is suspended and Core stays. [docs/methodology.md](docs/methodology.md) has the numbers, the study plan and the Anki settings.

## Layout

| Folder | Contents |
|---|---|
| [cards/](cards/) | Core cards, one file per subelement (`01-t1-rules.yaml` … `10-t0-safety.yaml`), plus optional one-line explanations for pool questions |
| [lessons/](lessons/) | One short lesson per Anki subject, named after it |
| [pool/](pool/) | The official pool text, verbatim, and its provenance |
| [practice-log/](practice-log/) | Practice-exam scores and misses |
| [docs/](docs/) | Methodology, sources, AI use |
| [build/](build/) | Deck build script and card schema |

## Build

```sh
pip install -r build/requirements.txt
python build/fetch_figures.py    # optional: the 3 official diagrams for 12 questions
python build/build_deck.py       # → dist/ham-technician.apkg
```

Import the `.apkg` into Anki. Re-importing an updated build updates cards and keeps your review history.

## Status

- [x] Official pool imported and checked ([pool/](pool/))
- [x] Core cards for all 10 subelements
- [x] Build script, methodology
- [x] Lessons for all 10 subjects
- [ ] Pool diagrams added (`build/fetch_figures.py`)
- [ ] Study and practice exams
- [ ] Exam result

*Study aid only, not legal advice. 47 CFR Part 97 is authoritative. Built with AI assistance; see [docs/ai-use.md](docs/ai-use.md).*
