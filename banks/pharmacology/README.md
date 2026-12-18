# Pharmacology PYQs

Ready: **490 questions in 13 chapters, 435 to prepare** after merging reworded repeats (628 exam appearances, 2010–2025 plus supplementary). References in the PDF are from Shanbhag, 5th edition. The original PDF is in `source/`.

Groups in this PDF: A long questions, B explain why, C mechanism of action, D short notes. RS, CNS and CVS print no Group A heading; their opening long questions are group A.

| Code | Chapter | Questions | To prepare | Paper |
|---|---|---|---|---|
| GEN | General Pharmacology | 54 | 51 | P1 |
| ANS | Autonomic Nervous System | 45 | 37 | P1 |
| AUT | Autacoids and Related Drugs | 28 | 26 | P1 + P2 |
| RS | Respiratory System | 19 | 15 | P1 |
| HOR | Hormones and Related Drugs | 66 | 56 | P2 |
| PNS | Peripheral Nervous System | 6 | 6 | P2 |
| CNS | Central Nervous System | 64 | 57 | P2 |
| CVS | Cardiovascular System | 43 | 37 | P1 |
| KID | Drugs Acting on Kidney | 16 | 14 | P1 |
| GIT | Gastrointestinal System | 24 | 22 | P2 |
| BLD | Drugs Affecting Blood and Blood Formation | 38 | 32 | P1 |
| AMA | Antimicrobial and Anticancer Agents | 81 | 76 | P2 |
| MISC | Miscellaneous Drugs | 6 | 6 | P1 + P2 |

## Blocks (one PDF each)

| Key | Chapters | Questions | To prepare |
|---|---|---|---|
| `general-ans` | GEN + ANS + RS | 118 | 103 |
| `cvs-blood` | CVS + KID + BLD | 97 | 83 |
| `neuro-autacoids` | CNS + PNS + AUT | 98 | 89 |
| `hormones-git` | HOR + GIT + MISC | 96 | 84 |
| `antimicrobials` | AMA | 81 | 76 |

A single chapter or a list also builds, e.g. `python3 build.py pharmacology cns` or `python3 build.py pharmacology cvs + kidney`.

Curated: all five blocks (`general-ans`, `cvs-blood`, `neuro-autacoids`, `hormones-git`, `antimicrobials`). A single chapter or a new list of chapters still needs its own file before building (README "Files of a subject").

## Notes from extraction

- The PDF already folds exact repeats into one line with several years, so many questions carry several sessions. Many supplementary sessions are printed with a year but no paper ("2014 SUPPLE").
- Session typos (SUPPEL, SSUPEL, SUUPLE, APPLE, 20166) are read as SUPPLE / 2016.
- Black page numbers printed after CVS-A9…A11 and HOR-B19 are kept only in `ref_raw`.
- Misplaced topics carry `fits`: CNS-B19, CNS-C9, CNS-D6 (muscle relaxants → PNS), CNS-D3 (prazosin), CVS-A16 (anaemia in pregnancy → blood), AMA-D28 (granisetron → GIT).
- Cross-chapter twins that cannot merge (bridges for curation): CNS-B19 ≈ PNS-B1 (succinylcholine apnoea); CNS-B1 ≈ PNS-B3 (adrenaline with local anaesthetic); GIT-C13 ≈ AUT-C4 (promethazine in motion sickness); KID-B5 ≈ CVS-C3 (furosemide in LVF); CVS-A3 ≈ KID-A3 (renin–angiotensin drugs).

Never reuse or link pathology or microbiology files.
