# Question banks (copied from Dr-Anmol/pyq-pdf)

Copied on 2026-12-19 from github.com/Dr-Anmol/pyq-pdf (commit 76bf743), everything except its git history, so this repo no longer depends on that one.

- `text/pharmacology_pyq.md`, `text/pathology_pyq.md`, `text/microbiology_pyq.md`: the readable banks. Every question in its exact words, with ×N asked, years, topic ranking and a paper-by-paper index. **Look PYQs up here.**
- `pharmacology/`, `pathology/`, `microbiology/`: the JSON source of truth (`questions.json`, `merges.json`, `blocks.json`, `topics/`) and the original question-paper PDFs in `source/`.
- `export_text.py` (+ `boards.py`): regenerates `text/` after a JSON change: `cd banks && python3 export_text.py`. Checked on copy: the output matches the original files.
- `build.py`, `pyq.css`, `README.md`, `ABOUT-pyq-pdf.md`: the Casebook PYQ PDF builder and its notes. It still works on request: it needs the design kit repo Dr-Anmol/make-pdf-kit cloned beside it (see `README.md`; run it from `banks/`). The new minimal answer PDFs use the builder at the repo root.

Rules: quote PYQ wording exactly with its ID; items marked ADDED were never asked. Codes repeat across subjects (CVS, KID, GIT, RS, CNS, MISC), so write the subject before another bank's ID, e.g. "Patho CVS-A3".
