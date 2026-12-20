# Build

Generates `dist/ham-technician.apkg` from the pool and the card files in `anki/cards/`.

```sh
pip install -r build/requirements.txt
python build/build_deck.py            # add --report to list pool questions no core card explains
```

Import the `.apkg` into Anki. Re-importing updates existing notes (matched by `id`, or by question id for pool cards) instead of duplicating them.

## Anki deck structure

```
Ham Technician
  1 FCC rules
    1 Purpose, license grant and key terms
    2 Frequencies, bands and power
    …
  2 Operating procedures
  …
  10 Safety
```

Subjects are numbered 1–10 in exam order (pool subelements T1 … T9, then T0); sections are numbered within each subject and match the pool groups (section 1 of subject 1 = group T1A). Subject names are in `AREAS` and section names in `SECTIONS` in `build/build_deck.py`. A core card goes in the section holding most of the pool questions it lists, ahead of that section's questions.

## Core card schema (`anki/cards/NN-*.yaml`, under `notes:`)

| Key | Required | Notes |
|---|---|---|
| `id` | yes | Stable, unique, never reused (e.g. `t5-ohms-law`). Changing it creates a new card |
| `type` | yes | `fact`, `concept` or `formula` |
| `source` | yes | CFR section or pool question ids |
| `pool` | recommended | List of pool question ids the card explains. Checked against the pool |
| `extra` | no | Shown on the back |
| `tags` | no | Extra tags; `life` marks the most useful-off-the-exam cards |

| Type | Fields | Rules |
|---|---|---|
| `fact` | `text` | Anki cloze syntax, `{{c1::...}}`. One fact per cloze |
| `concept` | `prompt`, `answer` | Ask *why* / *what do you do*, not a bare definition |
| `formula` | `prompt`, `formula`, `example` (optional) | The formula plus one worked example |

## Explanations (optional, under `explanations:` in the same file)

A one-line "why" shown on the back of a pool card, keyed by question id:

```yaml
explanations:
  T1C05: "Group D calls are 2×3 starting with K or W, like KF1XXX."
```

## Redundant questions (optional, under `redundant:` in the same file)

Pool questions left out of the deck because another question or core card already answers them:

```yaml
redundant:
  T5D01:
    by: T5D02
    why: "I = E ÷ R is E = I × R rearranged."
```

`by` must be a pool question or core card id that is not itself left out.

## Tags added automatically

- `core` or `pool`
- `area::<folder>`: suspend or unsuspend a subelement
- `group::<T1A…>` on pool cards; `has-core` when a core card explains it
- `type::<fact|concept|formula>` on core cards

The build fails and lists every problem if a core card is missing a field, has a duplicate id, or names a pool question that doesn't exist.

## Website

The lessons and docs are also published as a website, built with [MkDocs](https://www.mkdocs.org/) and the [Material theme](https://squidfunk.github.io/mkdocs-material/) from `mkdocs.yml`. The repository's markdown stays the single source: `build/make_site.py` copies the pages into `build/site_src/` (gitignored), points links to files the site doesn't include (cards, the pool text) at GitHub, and turns the hidden self-check answers into collapsible boxes. `build/site/extra.css` keeps the white diagrams readable in dark mode.

The site's **Flashcards** page shows the same cards as the deck, for review in the browser: `build/flashcards.py` turns the core cards in `anki/cards/` into `assets/flashcards.json` (one flashcard per cloze, grouped by the deck's subjects, without the section subdecks), and `build/site/flashcards.js` and `build/site/flashcards.css` run the page. These three files are shared with the other course websites and kept identical in each repository; course-specific settings stay in `build/make_site.py`.

```sh
pip install "mkdocs-material>=9.5" -r build/requirements.txt
python build/make_site.py && mkdocs serve    # live preview at http://127.0.0.1:8000
```

On every push to `main`, [.github/workflows/pages.yml](../.github/workflows/pages.yml) checks every relative link (`build/check_links.py`), builds the deck and the site, and deploys the site to GitHub Pages. It needs one setting: **Settings → Pages → Source: GitHub Actions**.

To show the link at the top of the repository page: click the gear next to **About** on the repository's main page and tick **Use your GitHub Pages website**.
