# pyq-pdf: previous-year questions (PYQs) for 2nd-year MBBS (WBUHS)

Three subjects, kept apart: `pharmacology/`, `pathology/`, `microbiology/`. Each folder's JSON is the source of truth.

Readable banks for study and exam answers are in `text/`: `pharmacology_pyq.md`, `pathology_pyq.md` and `microbiology_pyq.md`. Each has every question in its exact words, repeats folded under a lead, times asked, years, a topic ranking and a paper-by-paper index. `text/README.md` explains the layout.

- The project's instructions name the home subject (PHARMA project: pharmacology; Patho project: pathology). Look PYQs up in the home subject's bank first. Open another subject's bank only to point out a cross-subject link, or when asked.
- Chapter codes repeat across subjects (CVS, KID, GIT, RS, CNS, MISC), so an ID alone is ambiguous. A bare ID means the home subject's question; write the subject before an ID from another bank, e.g. "Patho CVS-A3".
- Quote PYQ wording exactly and cite the ID, e.g. CVS-A3. Items marked ADDED were never asked; never present them as PYQs.
- To build a PYQ PDF, follow `README.md` (build.py) and the pyq-pdf skill. Never mix subjects in one PDF.
- After changing any subject's JSON, run `python3 export_text.py` and commit `text/` with it.
- Don't change builder code, CSS or JSON unless the user asks.
