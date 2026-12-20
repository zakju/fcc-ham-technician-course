# Official question pool

[`anki/pool/technician-2026-2030.txt`](../anki/pool/technician-2026-2030.txt) is the text of the NCVEC 2026–2030 Technician (Element 2) pool and syllabus, released into the public domain by the NCVEC Question Pool Committee.

| | |
|---|---|
| Source file | [2026-2030 Technician Pool and Syllabus Public Release Feb 19 2026.docx](https://ncvec.org/downloads/2026-2030%20Technician%20Pool%20and%20Syllabus%20Public%20Release%20Feb%2019%202026.docx) |
| Source SHA-256 | `c3bb9ebf46730a9812ae854d12a93f07b7a38f521441e51c451e917ccb9e3a54` |
| Text SHA-256 | `c3e474c53d3e78f5bea574c3173a411b48e6baa7443f1cb05dfa7fe4214c792d` |
| Includes | Errata of Feb 19 2026 (T1C01, T5A05, T7A09, T0A10) |
| Edition and validity | [Sources](sources.md) |

**Extraction:** every paragraph of `word/document.xml`, its text runs joined, paragraphs separated by newlines. Nothing else was changed, so the file can be checked against the original.

[`build/pool.py`](../build/pool.py) parses it and checks that each subelement has the number of questions the syllabus states (409 total, 35 groups).

## Figures

Twelve questions (T6A09, T6C02–T6C11, T6D10) refer to diagrams T-1, T-2 and T-3, which are in [`anki/pool/figures/`](../anki/pool/figures/) and appear on those cards. They are the NCVEC's public-domain diagram images ([NCVEC Technician pool page](https://ncvec.org/index.php/2026-2030-technician-question-pool), files `Technician Diagram T1.jpg` to `T3.jpg`), stored as 1800 × 1200 four-level grayscale PNGs to keep them small. Downloaded 20 December 2026.
