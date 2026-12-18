# Build

Generates `dist/ham-technician.apkg` from the pool and the card files in `cards/`.

```sh
pip install -r build/requirements.txt
python build/build_deck.py            # add --report to list pool questions no core card explains
```

Import the `.apkg` into Anki. Re-importing updates existing notes (matched by `id`, or by question id for pool cards) instead of duplicating them.

## Anki deck structure

```
Ham Technician
  01-t1-rules
    T1A Purpose, license grant and key terms
    T1B Frequencies, bands and power
    …
  02-t2-operating
  …
```

One section per pool group. Section names are in `SECTIONS` in `build_deck.py`. A core card goes in the section holding most of the pool questions it lists, ahead of that section's questions.

## Core card schema (`cards/NN-*.yaml`, under `notes:`)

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

## Tags added automatically

- `core` or `pool`
- `area::<folder>`: suspend or unsuspend a subelement
- `group::<T1A…>` on pool cards; `has-core` when a core card explains it
- `type::<fact|concept|formula>` on core cards

The build fails and lists every problem if a core card is missing a field, has a duplicate id, or names a pool question that doesn't exist.
