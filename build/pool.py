"""Parse the official NCVEC Technician question pool text into Python objects.

The text in anki/pool/technician-2026-2030.txt is extracted verbatim from the NCVEC
.docx (see docs/question-pool.md). Run this file directly to check the parse:

    python build/pool.py
"""
import re
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
POOL_FILE = ROOT / "anki" / "pool" / "technician-2026-2030.txt"

SUB_RE = re.compile(
    r"^SUBELEMENT (T\d) - (.+?) \[(\d+) Exam Questions? - (\d+) Groups?\]\s*(?:(\d+) Questions)?\s*$")
GROUP_RE = re.compile(r"^(T\d[A-Z]) (.+)$")
QUESTION_RE = re.compile(r"^(T\d[A-Z]\d{2})\s*\(([A-D])\)\s*(?:\[(.+)\])?\s*$")
OPTION_RE = re.compile(r"^([A-D])\. (.*)$")
FIGURE_RE = re.compile(r"figure (T-\d)", re.I)


@dataclass
class Question:
    id: str
    answer: str              # official letter, A-D
    refs: str                # e.g. "97.119(a)" or "" when the pool gives none
    text: str
    options: dict            # letter -> option text

    @property
    def group(self) -> str:
        return self.id[:3]

    @property
    def subelement(self) -> str:
        return self.id[:2]

    @property
    def figure(self):
        m = FIGURE_RE.search(self.text)
        return m.group(1).upper() if m else None


@dataclass
class Subelement:
    id: str
    title: str
    exam_questions: int
    groups: dict = field(default_factory=dict)   # group id -> title
    pool_size: int = 0                           # as stated in the syllabus


def parse(path: Path = POOL_FILE):
    """Return (subelements, questions). Raises ValueError on anything unexpected."""
    lines = [l.rstrip() for l in path.read_text(encoding="utf-8").split("\n")]
    subs: dict[str, Subelement] = {}
    questions: dict[str, Question] = {}

    # The syllabus comes first and states the pool size per subelement.
    in_pool = False
    current_sub = None
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("FCC Element 2 Question Pool") and "Syllabus" not in line:
            in_pool = True
        m = SUB_RE.match(line)
        if m:
            sid = m.group(1)
            if sid not in subs:
                subs[sid] = Subelement(sid, m.group(2).title(), int(m.group(3)))
            if m.group(5):
                subs[sid].pool_size = int(m.group(5))
            current_sub = sid
            i += 1
            continue
        m = GROUP_RE.match(line)
        if m and current_sub and not QUESTION_RE.match(line) and not in_pool:
            subs[current_sub].groups[m.group(1)] = m.group(2)
        m = QUESTION_RE.match(line)
        if m and in_pool:
            qid, ans, refs = m.group(1), m.group(2), m.group(3) or ""
            i += 1
            text_lines = []
            while not OPTION_RE.match(lines[i]):
                text_lines.append(lines[i])
                i += 1
            options = {}
            while lines[i] != "~~" and not lines[i].startswith("~~"):
                om = OPTION_RE.match(lines[i])
                if not om:
                    raise ValueError(f"{qid}: unexpected line {lines[i]!r}")
                options[om.group(1)] = om.group(2).strip()
                i += 1
            if sorted(options) != ["A", "B", "C", "D"]:
                raise ValueError(f"{qid}: expected options A-D, got {sorted(options)}")
            if qid in questions:
                raise ValueError(f"{qid}: duplicate question id")
            questions[qid] = Question(qid, ans, refs.strip(), " ".join(t.strip() for t in text_lines), options)
        i += 1

    # Sanity checks against the syllabus.
    for sid, sub in subs.items():
        n = sum(1 for q in questions.values() if q.subelement == sid)
        if sub.pool_size and n != sub.pool_size:
            raise ValueError(f"{sid}: syllabus says {sub.pool_size} questions, parsed {n}")
        if len(sub.groups) != sub.exam_questions:
            raise ValueError(f"{sid}: {sub.exam_questions} exam questions but {len(sub.groups)} groups")
    return subs, questions


# Exam order of subelements (T0 Safety comes last).
SUB_ORDER = ["T1", "T2", "T3", "T4", "T5", "T6", "T7", "T8", "T9", "T0"]


if __name__ == "__main__":
    subs, qs = parse()
    total_exam = sum(s.exam_questions for s in subs.values())
    print(f"{len(qs)} questions, {sum(len(s.groups) for s in subs.values())} groups, "
          f"{total_exam} questions per exam")
    for sid in SUB_ORDER:
        s = subs[sid]
        n = sum(1 for q in qs.values() if q.subelement == sid)
        print(f"  {sid} {s.title:<40} {n:>3} in pool, {s.exam_questions} on exam")
    figs = sorted(q.id for q in qs.values() if q.figure)
    print("Figure questions:", ", ".join(figs))
