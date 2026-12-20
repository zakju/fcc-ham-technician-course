#!/usr/bin/env python3
"""Build the Ham Technician Anki deck.

The deck is split into 35 small sections, one per pool group (T1A, T1B, ... T0C),
each holding about 11-16 cards:

  Core cards   hand-written (anki/cards/NN-*.yaml): the concepts worth keeping for life. Each
               lists the pool questions it explains and is placed in the section where
               most of them are, ahead of that section's questions
  Pool cards   one per official pool question, generated from anki/pool/technician-2026-2030.txt,
               with the answer options in a fixed scrambled order so the answer is learned,
               not the letter

Usage:
    python build/build_deck.py             # -> dist/ham-technician.apkg
    python build/build_deck.py --report    # also list pool questions no core card covers

Every note has a stable id, so re-importing an updated build updates cards and keeps
review history. See docs/build.md for the card schema.
"""
import argparse
import html
import random
import re
import sys
from pathlib import Path

import genanki
import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pool import SUB_ORDER, parse  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
FIGURES = ROOT / "anki" / "pool" / "figures"

# Card file per subelement (anki/cards/<file>.yaml) and its Anki name, in exam order.
# In Anki, subjects and sections are numbered 1, 2, 3 ... plus their names.
AREAS = {
    "T1": ("01-t1-rules", "FCC rules"),
    "T2": ("02-t2-operating", "Operating procedures"),
    "T3": ("03-t3-propagation", "Radio waves and propagation"),
    "T4": ("04-t4-station", "Station setup and controls"),
    "T5": ("05-t5-electrical", "Electrical principles"),
    "T6": ("06-t6-components", "Components"),
    "T7": ("07-t7-circuits", "Practical circuits"),
    "T8": ("08-t8-signals", "Signals and emissions"),
    "T9": ("09-t9-antennas", "Antennas and feed lines"),
    "T0": ("10-t0-safety", "Safety"),
}
ROOT_DECK = "Ham Technician"
DECK_ID_BASE = 1_826_200_000_000  # fixed forever; changing it creates new decks
GUID_NS = "ham-tech-2026"

# Short section names for the Anki subdecks, one per pool group.
SECTIONS = {
    "T1A": "Purpose, license grant and key terms",
    "T1B": "Frequencies, bands and power",
    "T1C": "License classes, call signs and renewal",
    "T1D": "Allowed and prohibited transmissions",
    "T1E": "Control operators and control types",
    "T1F": "Station ID, repeaters and third parties",
    "T2A": "Calling, frequencies and offsets",
    "T2B": "Repeaters, tones, DMR and Q signals",
    "T2C": "Emergencies, nets and traffic",
    "T3A": "Fading, multipath and polarization",
    "T3B": "Wavelength, frequency and the spectrum",
    "T3C": "Propagation modes and the radio horizon",
    "T4A": "Station setup and power",
    "T4B": "Radio controls and digital radio setup",
    "T5A": "Current, voltage, AC and DC",
    "T5B": "Unit conversions and decibels",
    "T5C": "Capacitance, inductance, impedance and power",
    "T5D": "Ohm's law, series and parallel",
    "T6A": "Resistors, capacitors, inductors, switches, batteries",
    "T6B": "Diodes and transistors",
    "T6C": "Schematic symbols",
    "T6D": "What components do",
    "T7A": "Receivers, transmitters and their parts",
    "T7B": "Interference and audio problems",
    "T7C": "SWR, feed lines and dummy loads",
    "T7D": "Meters and soldering",
    "T8A": "FM, SSB and bandwidth",
    "T8B": "Satellites",
    "T8C": "Direction finding, contests and internet linking",
    "T8D": "Digital modes",
    "T9A": "Antennas",
    "T9B": "Feed lines, tuners and connectors",
    "T0A": "Electrical safety and batteries",
    "T0B": "Tower and antenna safety",
    "T0C": "RF exposure",
}

CSS = """
.card { font-family: -apple-system, "Segoe UI", Roboto, sans-serif; font-size: 20px;
        text-align: left; color: #1a1a1a; background: #fff; line-height: 1.45; }
.nightMode .card, .night_mode .card { color: #eee; background: #1e1e1e; }
.cloze { font-weight: bold; color: #0a58ca; }
.nightMode .cloze, .night_mode .cloze { color: #6ea8fe; }
.qid { font-size: 0.7em; opacity: 0.55; margin-bottom: 0.6em; }
ol.opts { list-style: upper-alpha; padding-left: 1.6em; }
ol.opts li { margin: 0.3em 0; }
ol.opts li.right { color: #198754; font-weight: bold; }
.nightMode ol.opts li.right, .night_mode ol.opts li.right { color: #75b798; }
ol.opts.answered li:not(.right) { opacity: 0.45; }
.extra, .explain { margin-top: 1em; font-size: 0.92em; }
.formula { font-family: ui-monospace, Menlo, Consolas, monospace; font-size: 1.1em; }
.src { margin-top: 1.2em; font-size: 0.75em; opacity: 0.7; }
.src a { color: inherit; }
img { max-width: 100%; }
"""

SRC_HTML = ('<div class="src">{{#Source}}Source: {{Source}}{{/Source}}'
            "{{#Covers}} · Pool: {{Covers}}{{/Covers}}</div>")
CORE_COMMON = ["Extra", "Source", "Covers"]

MODELS = {
    "fact": genanki.Model(
        1_826_200_000_001, "HamTech Fact (cloze)",
        fields=[{"name": "Text"}] + [{"name": f} for f in CORE_COMMON],
        templates=[{
            "name": "Cloze",
            "qfmt": "{{cloze:Text}}",
            "afmt": "{{cloze:Text}}<div class='extra'>{{Extra}}</div>" + SRC_HTML,
        }],
        css=CSS, model_type=genanki.Model.CLOZE,
    ),
    "concept": genanki.Model(
        1_826_200_000_002, "HamTech Concept",
        fields=[{"name": "Prompt"}, {"name": "Answer"}] + [{"name": f} for f in CORE_COMMON],
        templates=[{
            "name": "Concept",
            "qfmt": "{{Prompt}}",
            "afmt": "{{FrontSide}}<hr id=answer>{{Answer}}"
                    "<div class='extra'>{{Extra}}</div>" + SRC_HTML,
        }],
        css=CSS,
    ),
    "formula": genanki.Model(
        1_826_200_000_003, "HamTech Formula",
        fields=[{"name": "Prompt"}, {"name": "Formula"}, {"name": "Example"}]
               + [{"name": f} for f in CORE_COMMON],
        templates=[{
            "name": "Formula",
            "qfmt": "{{Prompt}}",
            "afmt": "{{FrontSide}}<hr id=answer><div class='formula'>{{Formula}}</div>"
                    "{{#Example}}<div class='extra'><b>Example:</b> {{Example}}</div>{{/Example}}"
                    "<div class='extra'>{{Extra}}</div>" + SRC_HTML,
        }],
        css=CSS,
    ),
    "pool": genanki.Model(
        1_826_200_000_004, "HamTech Pool question",
        fields=[{"name": "QID"}, {"name": "Question"}, {"name": "Figure"},
                {"name": "Options"}, {"name": "OptionsAnswered"},
                {"name": "Explain"}, {"name": "Ref"}],
        templates=[{
            "name": "Pool",
            "qfmt": "<div class='qid'>{{QID}}</div>{{Question}}{{#Figure}}<div>{{Figure}}</div>{{/Figure}}"
                    "{{Options}}",
            "afmt": "<div class='qid'>{{QID}}</div>{{Question}}{{#Figure}}<div>{{Figure}}</div>{{/Figure}}"
                    "<hr id=answer>{{OptionsAnswered}}"
                    "{{#Explain}}<div class='explain'>{{Explain}}</div>{{/Explain}}"
                    "{{#Ref}}<div class='src'>Rule: {{Ref}}</div>{{/Ref}}",
        }],
        css=CSS,
    ),
}

CORE_FIELDS = {
    "fact": ["text"],
    "concept": ["prompt", "answer"],
    "formula": ["prompt", "formula", "example"],
}
OPTIONAL = {"example"}

KEEP_LAST = re.compile(r"^(All (of )?these|None of these|Both )", re.I)
CFR_RE = re.compile(r"\b(97|1)\.(\d+)")


def tag(s: str) -> str:
    return s.strip().replace(" ", "_")


def deck_id(n: int) -> int:
    return DECK_ID_BASE + n


def scrambled(q):
    """Options in a stable per-question order. 'All these choices' answers stay last."""
    letters = list("ABCD")
    movable = [l for l in letters if not KEEP_LAST.match(q.options[l])]
    fixed = [l for l in letters if l not in movable]
    random.Random(f"{GUID_NS}:{q.id}").shuffle(movable)
    return movable + fixed


def ref_html(refs: str) -> str:
    if not refs:
        return ""
    m = CFR_RE.search(refs)
    text = html.escape(f"47 CFR {refs}")
    if not m:
        return text
    url = f"https://www.ecfr.gov/current/title-47/section-{m.group(1)}.{m.group(2)}"
    return f'<a href="{url}">{text}</a>'


def figure_html(fig, media, warnings):
    if not fig:
        return ""
    for ext in ("png", "jpg"):
        path = FIGURES / f"{fig}.{ext}"
        if path.exists():
            media.add(str(path))
            return f'<img src="{path.name}">'
    warnings.add(fig)
    return f"<i>See figure {fig} in the pool's diagrams PDF.</i>"


def home_group(card, sid):
    """The section a core card goes in: the group holding most of its pool questions."""
    groups = [p[:3] for p in card.get("pool") or [] if p[:2] == sid]
    if not groups:
        return None
    return max(dict.fromkeys(groups), key=groups.count)


def load_yaml(path: Path):
    if not path.exists():
        return {}
    return yaml.safe_load(path.read_text(encoding="utf-8")) or {}


def build(out: Path, report: bool) -> int:
    subs, questions = parse()
    errors, media, fig_missing = [], set(), set()
    decks, seen, covered, redundant = [], set(), {}, {}
    counts = {"core": 0, "pool": 0}

    for n, sid in enumerate(SUB_ORDER):
        folder, title = AREAS[sid]
        group_ids = list(subs[sid].groups)
        missing = [g for g in group_ids if g not in SECTIONS]
        if missing:
            errors.append(f"SECTIONS has no name for {missing}")
            continue
        section = {}
        for g in group_ids:
            k = 100 + 4 * SUB_ORDER.index(sid) * 10 + group_ids.index(g)
            subject = f"{SUB_ORDER.index(sid) + 1} {title}"
            name = f"{group_ids.index(g) + 1} {SECTIONS[g]}"
            section[g] = genanki.Deck(deck_id(k), f"{ROOT_DECK}::{subject}::{name}")
            decks.append(section[g])
        area_tag = f"area::{folder}"

        # Core cards
        data = load_yaml(ROOT / "anki" / "cards" / f"{folder}.yaml")
        for c in data.get("notes") or []:
            where = f"anki/cards/{folder}.yaml id={c.get('id')!r}"
            ctype = c.get("type")
            if ctype not in CORE_FIELDS:
                errors.append(f"{where}: unknown type {ctype!r}")
                continue
            if not c.get("id"):
                errors.append(f"{where}: missing id")
                continue
            if c["id"] in seen:
                errors.append(f"{where}: duplicate id")
                continue
            seen.add(c["id"])
            if not c.get("source"):
                errors.append(f"{where}: missing source")
                continue
            pool_ids = c.get("pool") or []
            bad = [p for p in pool_ids if p not in questions]
            if bad:
                errors.append(f"{where}: unknown pool ids {bad}")
                continue
            fields = []
            for f in CORE_FIELDS[ctype]:
                val = c.get(f)
                if val is None and f not in OPTIONAL:
                    errors.append(f"{where}: missing field `{f}`")
                    break
                fields.append(str(val or "").strip())
            else:
                if ctype == "fact" and "{{c1::" not in fields[0]:
                    errors.append(f"{where}: fact text needs a {{{{c1::...}}}} cloze")
                    continue
                for p in pool_ids:
                    covered.setdefault(p, []).append(c["id"])
                fields += [str(c.get("extra", "")).strip(), str(c["source"]).strip(),
                           ", ".join(pool_ids)]
                tags = ["core", f"type::{ctype}", area_tag] + [tag(t) for t in c.get("tags", [])]
                home = home_group(c, sid) or group_ids[0]
                section[home].add_note(genanki.Note(
                    model=MODELS[ctype], fields=fields, tags=tags,
                    guid=genanki.guid_for(GUID_NS, c["id"])))
                counts["core"] += 1

        # Pool cards, minus those another question or card already answers
        for qid, r in (data.get("redundant") or {}).items():
            if qid not in questions or qid[:2] != sid:
                errors.append(f"anki/cards/{folder}.yaml redundant: {qid} is not a {sid} pool question")
            elif not isinstance(r, dict) or not r.get("by") or not r.get("why"):
                errors.append(f"anki/cards/{folder}.yaml redundant: {qid} needs `by` and `why`")
            else:
                redundant[qid] = r
        explain = data.get("explanations") or {}
        for qid in explain:
            if qid not in questions:
                errors.append(f"anki/cards/{folder}.yaml explanations: unknown pool id {qid}")
        for q in sorted((q for q in questions.values() if q.subelement == sid), key=lambda q: q.id):
            if q.id in redundant:
                continue
            order = scrambled(q)
            items = [(l, html.escape(q.options[l])) for l in order]
            opts = "<ol class='opts'>" + "".join(f"<li>{t}</li>" for _, t in items) + "</ol>"
            answered = "<ol class='opts answered'>" + "".join(
                f"<li class='right'>{t}</li>" if l == q.answer else f"<li>{t}</li>"
                for l, t in items) + "</ol>"
            tags = ["pool", f"group::{q.group}", area_tag]
            if q.id in covered:
                tags.append("has-core")
            section[q.group].add_note(genanki.Note(
                model=MODELS["pool"],
                fields=[q.id, html.escape(q.text), figure_html(q.figure, media, fig_missing),
                        opts, answered, str(explain.get(q.id, "")).strip(), ref_html(q.refs)],
                tags=tags, guid=genanki.guid_for(GUID_NS, q.id)))
            counts["pool"] += 1

    for qid, r in redundant.items():
        by = str(r["by"])
        if by not in questions and by not in seen:
            errors.append(f"redundant {qid}: `by` {by} is not a pool question or core card id")
        elif by in redundant:
            errors.append(f"redundant {qid}: `by` {by} is itself left out")

    if errors:
        print("Build failed:\n  " + "\n  ".join(errors), file=sys.stderr)
        return 1

    pkg = genanki.Package(decks)
    pkg.media_files = sorted(media)
    pkg.write_to_file(out)
    print(f"Wrote {counts['core']} core notes and {counts['pool']} pool notes to {out} "
          f"({len(redundant)} redundant pool questions left out)")
    kept = [q for q in questions if q not in redundant]
    explained = sum(q in covered for q in kept)
    print(f"Core cards explain {explained} of the {len(kept)} pool questions in the deck "
          f"({100 * explained // len(kept)}%)")
    if fig_missing:
        print(f"Note: figures {', '.join(sorted(fig_missing))} not found in anki/pool/figures/")
    if report:
        for sid in SUB_ORDER:
            missing = sorted(q for q in kept if q[:2] == sid and q not in covered)
            print(f"  {sid}: {len(missing)} without a core card: {' '.join(missing)}")
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", type=Path, default=ROOT / "dist" / "ham-technician.apkg")
    ap.add_argument("--report", action="store_true", help="list pool questions without a core card")
    args = ap.parse_args()
    args.out.parent.mkdir(parents=True, exist_ok=True)
    sys.exit(build(args.out, args.report))
