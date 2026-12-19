# FCC Ham Technician Anki

An Anki deck for the FCC Amateur Radio **Technician** exam (Element 2), built from the official 2026–2030 NCVEC question pool ([sources](docs/sources.md)).

**The experiment:** pass the exam with as little study time as possible, while still learning the concepts that stay useful long after it: Ohm's law, RF and electrical safety, how repeaters and antennas work, and what you're allowed to do on the air.

## How it works

Every exam question comes word for word from the public pool, so the deck has two layers:

- **Core:** hand-written cards for the concepts, rules and formulas worth keeping for life. Each lists the pool questions it explains.
- **Pool:** the official questions, with the answer options scrambled so the answer is learned, not the letter. Questions that another question already answers are left out.

The deck is split into small sections, one per pool topic. In each section the Core cards come first, so its Pool cards go fast. After the exam, Pool is suspended and Core stays. [docs/methodology.md](docs/methodology.md) has the numbers, the study plan and the Anki settings.

## Layout

| Folder | Contents |
|---|---|
| [cards/](cards/) | Core cards, one file per subelement (`01-t1-rules.yaml` … `10-t0-safety.yaml`), plus optional one-line explanations for pool questions |
| [research/](research/) | Short lessons for the concept-heavy subelements, named after their Anki subjects |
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
- [x] Lessons for the concept-heavy subelements
- [ ] Pool diagrams added (`build/fetch_figures.py`)
- [ ] Study and practice exams
- [ ] Exam result

*Study aid only, not legal advice. 47 CFR Part 97 is authoritative. Built with AI assistance; see [docs/ai-use.md](docs/ai-use.md).*
