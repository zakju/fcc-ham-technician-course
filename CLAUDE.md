# FCC Ham Technician Course: Instructions for Claude

An Anki deck and markdown lessons for studying the FCC Amateur Radio Technician license exam. The structure is set by the study goals, not the engineering methodology of the project repositories.

## Working rules

- **Commits:** author `zakju <366307772+zakju@users.noreply.github.com>`; end every commit message with `Co-authored-by: Claude <noreply@anthropic.com>`.
- **Pushing:** commit locally, then wait. When the owner says "push", push the commits straight to `main`, with no pull request and no manual merge, so the site deploys. (Owner's decision, 2026-12-20; it replaced pushing a branch and opening a pull request for the owner to merge.)
- **Records are the owner's:** log only what the owner reported or what a source states. Never fill in settings, results or measurements that weren't given; write "Not recorded" instead.
- **Decisions change:** when the owner revises a decision, update every place that states it and note what it replaced. Don't add tools, parts or options the owner hasn't considered.

## Writing

- **No first person** anywhere in the repository (no "I", "my", "we", "our"). Write in plain, professional third person, so the repository reads as a portfolio and can become a group project.
- **One fact, one place:** state each fact once and link to it elsewhere; avoid repeating content across files.
- **Cite sources** for every finding, using the file's source list.
- Before committing, check that every relative link resolves (`python build/check_links.py`) and that no file contradicts another.

## Publishing safely

The repository is public, so nothing goes in that could be used against the owner or the project:

- No serial numbers, registration numbers, license numbers or call signs, account names, addresses, locations or other personal information
  - Exception (owner's decision, 2026-12-20): the "free resource" note on the website's home page (`lessons/README.md`) credits the owner by the GitHub handle `zakju`. This applies to that note only; it replaced the anonymous "its author".
- No unfixed weaknesses or details an attacker could use
- Third-party files go in only when their license allows it (public domain, CC0, CC BY or CC BY-SA for content; MIT, BSD, Apache or similar for code), with the designer and source credited; non-commercial (NC) or no-derivatives (ND) material is linked only, and files whose license forbids sharing stay local, in a gitignored folder
- Original content is licensed CC BY-SA 4.0 and code MIT; see [LICENSE-CONTENT](LICENSE-CONTENT) and [LICENSE](LICENSE). (Owner's decision, 2026-12-20, so the courses are free and open and can reuse other open material; it replaced CC BY-NC-ND 4.0.)

## Repository-specific rules

- **Anki folder:** The card files (`anki/cards/`) and the question pool the pool cards come from (`anki/pool/`) live in `anki/`; the build scripts read them from there, and no deck sources sit in the repository root. This is the standard layout for every course repository, including new ones (owner's decision, 2026-12-20; it replaced card folders in the root).
- **Official sources first:** the current question pool and FCC Part 97 are the primary sources; link them on the cards and in the notes.
- **Call sign:** once the license is issued, the call sign stays out of this repository (it is tied to a name and address in the FCC's public database).
