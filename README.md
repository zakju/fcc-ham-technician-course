# FCC Ham Technician Course

Short lessons and an Anki deck for passing the FCC Amateur Radio **Technician** exam, built from the official 2026–2030 question pool.

> **No longer updated (since December 2026).** Rules, fees and exam procedures change. Check the current [47 CFR Part 97](https://www.ecfr.gov/current/title-47/chapter-I/subchapter-D/part-97), the [FCC](https://www.fcc.gov/wireless/bureau-divisions/mobility-division/amateur-radio-service) and the [question pool](https://ncvec.org/index.php/2026-2030-technician-question-pool) before relying on anything here.
>
> **Superseded by [Meletria](https://www.meletria.com).** A new radio course is planned there and is not online yet (December 2026). Meletria is an invite-only beta for now; this course stays free to read.

## 📖 [Open the course website](https://zakju.github.io/fcc-ham-technician-course/)

All ten lessons, with diagrams, search and self-check questions. The website's home page explains [how to study](https://zakju.github.io/fcc-ham-technician-course/#how-to-study); the Anki settings and daily routine are under [Using the deck](#using-the-deck).

## Goal

1. **Pass the Technician exam** ([format and passing score](docs/taking-the-exam.md#at-a-glance)).
2. **Spend as little study time as possible** getting there.
3. **Keep the concepts that stay useful after the exam:** Ohm's law, RF and electrical safety, how repeaters and antennas work, and what is allowed on the air.

## Measuring results

| Goal | Measure | Result |
|---|---|---|
| Pass | Final exam score, and whether the ready criteria predicted it | Not recorded |
| Little time | Total study time and days from first card to ready (Anki stats) | Not recorded |
| Lasting concepts | Core card retention (Anki stats, `tag:core`) 3 and 12 months after the exam | Not recorded |

## Get the deck

```sh
pip install -r build/requirements.txt
python build/build_deck.py       # → dist/ham-technician.apkg
```

Import the `.apkg` into Anki. Importing a newer build keeps the review history. Details are in [docs/build.md](docs/build.md).

## Using the deck

Every exam question comes word for word from the public question pool, so the deck includes the pool. The pool gives the answers but not the understanding, so a small set of hand-written core cards carries that.

| Layer | Cards | Purpose | After the exam |
|---|---|---|---|
| Core | 81 notes, hand-written | Concepts, rules and formulas worth keeping. Each lists the pool questions it explains (336 of the 380 pool notes covered). | Keep reviewing |
| Pool | 380 notes, generated | Exam questions, options scrambled so letters can't be learned (real exams shuffle them too). | Suspend |

29 pool questions are left out because another question or a core card already gives the answer: the three forms of Ohm's law, repeat calculations with different numbers, unit conversions that use the same prefix step, and the same fact asked twice. Each is listed under `redundant:` in its subject's file in [anki/cards/](anki/cards/), with the question that covers it.

**Settings** (Deck options for the *Ham Technician* deck):

- New cards/day: **40**. The deck is about 480 cards, so this introduces everything in about two weeks.
- Maximum reviews/day: 9999 (never let reviews pile up).
- FSRS on, desired retention **0.85** while preparing. That is above the [passing score](docs/taking-the-exam.md#at-a-glance), and lower retention means fewer reviews.
- New card order: *deck order*, so sections come in order and each shows its core cards before its questions.

**Routine:**

1. The deck has 10 subjects split into 35 sections, one per pool group, with 8–18 cards each ([how the exam draws from them](docs/taking-the-exam.md#at-a-glance)). A section is a good single sitting: click it in Anki to study only that section, and move on once its cards are no longer new.
2. Read a subject's lesson once before starting it, in the order the [home page](lessons/README.md#how-to-study) suggests.
3. Clear reviews first, then new cards. Expect roughly 20–30 minutes a day in the first two weeks, less after.
4. When a pool card won't stick, read its core card (the Pool line on core cards names the questions it explains), or add a one-line explanation under `explanations:` in that subject's card file. The 44 pure-trivia questions get no extra cards; just learn the pool card.

**After the exam:** suspend the pool cards (search `tag:pool` in the browser, select all, Suspend), raise desired retention to 0.9, and keep reviewing the core cards (`tag:core`). Cards tagged `life` are the most useful off the exam.

## What's in the repository

| Folder | Contents |
|---|---|
| [lessons/](lessons/README.md) | The lessons the website is built from |
| [anki/cards/](anki/cards/) | The deck's hand-written cards, one file per subject |
| [anki/pool/](anki/pool/) | The official question pool, verbatim, and its three diagrams ([about the pool](docs/question-pool.md)) |
| [docs/](docs/) | [Taking the exam](docs/taking-the-exam.md), [sources](docs/sources.md), [AI use](docs/ai-use.md), [the question pool](docs/question-pool.md), [build](docs/build.md) |
| [build/](build/) | Deck and website build scripts |

## License

Free and open: content is licensed [CC BY-SA 4.0](LICENSE-CONTENT) and code [MIT](LICENSE). Code means the source code in `build/` and `.github/`; everything else original (lessons, cards, diagrams, documents) is content. Both allow sharing, changing and reuse, including commercial, with credit; adapted content must keep the same license. Official sources stay public domain.

*Study aid only, not legal advice. 47 CFR Part 97 is authoritative.*
