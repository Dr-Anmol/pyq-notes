# Text banks (for Claude Projects)

One readable file per subject, generated from that subject's JSON by `export_text.py`. Don't edit them by hand: change the JSON, run `python3 export_text.py`, and commit both.

| File | Subject | Use it in |
|---|---|---|
| `pharmacology_pyq.md` | Pharmacology | the PHARMA project (home subject) |
| `pathology_pyq.md` | Pathology | the Patho project (home subject) |
| `microbiology_pyq.md` | Microbiology | a Micro project, or for cross-subject links |

Each file holds:

1. **Chapters at a glance**: questions, questions to prepare, appearances, appearances since 2022, last year asked, Paper 1 / Paper 2.
2. **Focus map by block**: every curated topic ranked by times asked, then the most recent year, with TOP, HOT and DUE tags; patterns; X vs Y questions; links to other chapters; and important questions never asked, marked ADDED.
3. **Every question by chapter and group**, in its exact words: ×N asked, stars, RECENT, topic, marks, papers, topic reference, and every reworded repeat under its lead.
4. **Paper-by-paper index**: the question IDs of every paper, newest first.

## Connecting this folder to a Claude project

- **New projects (coordinator + threads):** add the repository `Dr-Anmol/pyq-pdf` in Project settings > Environment. Every thread clones it and reads `CLAUDE.md`, which points here. The project's instructions name the home subject.
- **Classic projects:** in project knowledge, choose + > GitHub, pick this repository, and select only the `text/` folder. Press Sync after the files change.

Both the PHARMA and the Patho projects can connect the same folder. Each project's instructions tell Claude which subject is home, so each focuses on its own subject and uses the others only for links.
