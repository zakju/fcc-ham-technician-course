# Methodology

**Goal:** pass the Technician exam with the least study time, and come away understanding the things that matter on the air and around electricity for the rest of your life.

## How this differs from the Part 107 deck

The [Part 107 deck](https://github.com/zakju/part-107-course) keeps question banks out of Anki, because the FAA test isn't drawn from a public bank. The ham exam is: every question comes word for word from the public, 409-question NCVEC pool. Drilling the pool is therefore the shortest path to passing, and leaving it out would cost time for no benefit. What the pool doesn't give you is understanding, so a small set of core cards carries that.

| Layer | Cards | Purpose | After the exam |
|---|---|---|---|
| Core | 81 notes, hand-written | Concepts, rules and formulas worth keeping. Each lists the pool questions it explains (336 of the 380 pool notes covered). | Keep reviewing |
| Pool | 380 notes, generated | Exam questions, options scrambled so letters can't be learned. 29 are left out because knowing another question answers them (see below). | Suspend |

## Redundant questions

A pool question is left out of the deck when knowing another question, or a core card, already gives its answer: the three forms of Ohm's law, repeat calculations with different numbers, unit conversions that use the same prefix step, and the same fact asked twice in different subelements. Each one is listed under `redundant:` in its subelement's card file in [cards/](../cards/), with the question that covers it and why. If one of them comes up on the exam, the covering question answers it.

## The exam in numbers

- 35 questions, one from each of the 35 pool groups (T1A, T1B, … T0C). Pass = 26 correct (74%) ([47 CFR 97.503](https://www.ecfr.gov/current/title-47/section-97.503)).
- Weight by subelement: T1 Rules 6, T5 Electrical 4, T6 Components 4, T7 Circuits 4, T8 Signals 4, T2 Operating 3, T3 Propagation 3, T0 Safety 3, T4 Station 2, T9 Antennas 2.
- Answer order is shuffled on real exams, which is why the deck shuffles too.

## Study plan

1. **Settings** (Deck options for the *Ham Technician* deck):
   - New cards/day: **40**. The whole deck is about 480 cards, so this introduces everything in about two weeks.
   - Maximum reviews/day: 9999 (never let reviews pile up).
   - FSRS on, desired retention **0.85** while preparing. The exam needs 74%, and lower retention means fewer reviews.
   - New card order: *deck order*, so sections come in order and each shows its Core cards before its questions.
2. **Sections:** the deck has 10 numbered subjects split into 35 numbered sections, one per pool group, with 8–18 cards each; one exam question comes from each. A section is a good single sitting: click it in Anki to study only that section, and move on once its cards are no longer new.
3. **Lessons first:** before starting a subject, read its [lesson](../research/README.md) once (5–10 minutes). Anki is for remembering, not first understanding.
4. **Order:** follow the numbers, or start with subject 5, Electrical principles: Ohm's law and units make subjects 6, 7 and 9 much easier.
5. **Daily:** clear reviews first, then new cards. Expect roughly 20–30 minutes a day in the first two weeks, less after.
6. **When a pool card won't stick,** read its core card (the Pool line on core cards names the questions it explains), or add a one-line explanation under `explanations:` in that subelement's card file. Don't add cards for the 44 pure-trivia questions; just learn the pool card.
7. **Practice exams** from about day 10, outside Anki, on any free online simulator that draws 35 questions from the current pool in exam proportions. Log scores in [practice-log/](../practice-log/).

## Ready criteria

- Three practice exams in a row at **30/35 (85%) or better**
- No subelement consistently below 70% in the practice log

Then book a session with a volunteer examiner team. Exam and FCC application fees change, so check them when booking.

## After the exam

- Suspend Pool cards: search `tag:pool` in the browser, select all, Suspend.
- Raise desired retention to 0.9 for the Core cards (`tag:core`) and keep reviewing. They're the part worth keeping; cards tagged `life` are the most useful off the exam.

## What gets measured

- Practice-exam scores over time, by subelement
- Total study time (Anki stats) until ready
- Final exam score
