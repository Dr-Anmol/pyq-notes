# Microbiology PYQs

Ready: **446 questions in 12 chapters, 353 to prepare** after merging reworded repeats (557 exam appearances, 2010–2025 plus supplementary). References in the PDF are from Apurba Sastry, 4th edition. The original PDF is in `source/`.

Groups in this PDF: A long questions, B short notes, C comment on, D differences.

| Code | Chapter | Questions | To prepare |
|---|---|---|---|
| GM | General Microbiology | 61 | 56 |
| IMM | Immunology | 52 | 49 |
| HIC | Hospital Infection Control | 23 | 22 |
| BSI | Bloodstream and Cardiovascular System | 81 | 54 |
| GIT | Gastrointestinal System | 39 | 31 |
| HEP | Hepatobiliary System | 17 | 13 |
| SST | Skin, Soft Tissue and Musculoskeletal System | 35 | 27 |
| RS | Respiratory Tract | 41 | 31 |
| CNS | Central Nervous System | 50 | 35 |
| UGT | Urogenital Tract | 33 | 22 |
| MISC | Miscellaneous Infections | 9 | 8 |
| ANX | Annexures | 5 | 5 |

## Blocks (one PDF each)

| Key | Chapters | Questions | To prepare |
|---|---|---|---|
| `general-immunology` | GM + IMM + HIC | 136 | 127 |
| `bloodstream` | BSI + MISC + ANX | 95 | 67 |
| `gut-urogenital` | GIT + HEP + UGT | 89 | 66 |
| `resp-cns-skin` | RS + CNS + SST | 126 | 93 |

A single chapter or a list also builds, e.g. `python3 build.py microbiology immunology` or `python3 build.py microbiology git + hep`.

Curated: all four blocks (`general-immunology`, `bloodstream`, `gut-urogenital`, `resp-cns-skin`). A single chapter or a new list of chapters still needs its own file before building (README "Files of a subject").

## Notes from extraction

- The PDF already folds exact repeats into one line with several years, so many questions carry several sessions.
- RS group A has two questions numbered 11 in the PDF; IDs run in order, so RS-A12…A15 carry `pdf_num` 11…14.
- RS-A9 prints "100○C" in the PDF; it is stored as "100°C" (the degree sign it stands for), because ○ is not in the board fonts.
- Red notes that answer the question, "Similar to Q.." and two Hindi asides are kept only in `ref_raw`.
- Cross-chapter twins that cannot merge (bridges for curation): GIT-C10 = BSI-C28 (Taenia gravid segment); UGT-C3 ≈ CNS-C4 (rapid diagnosis of fungal meningitis); GM-C23 ≈ IMM-C23 (interferon); BSI-D7 ≈ CNS-D5 (Cryptococcus vs Candida).

Never reuse or link pathology or pharmacology files.
