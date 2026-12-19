# Pharmacology progress

Update this after every delivered PDF. IDs from banks/text/pharmacology_pyq.md.

## Plan (2026-12-19)
Unit by unit (bank blocks; Unit 1 = GEN + ANS + RS). Subject order: Pharma Unit 1 → Patho Unit 1 → Micro Unit 1, then next units. Restart Unit 1 from the beginning: **long questions (A) first**, 5 per PDF; then Explain why (B) from GEN-B1, Mechanism (C), Short notes (D).

Unit 1 long questions (21 to prepare; rewordings are covered with their lead):
1. PDF 1: GEN-A1, A2, A3 (+A5), A4 (+A8), A6, A7
2. PDF 2: ANS-A1 (+A5), A2 (+A6), A3, A4, A7
3. PDF 3: ANS-A8 (+A11, A13), A9, A10, A12, A14, A15
4. PDF 4: RS-A1 (+A3, A7), A2, A4 (+A5, A6), A8

## Workflow (decided 2026-12-19)
- Claude Duet (no Chrome, no Wikipedia) WRITES question files, pushes them, and adds a progress row "question file only, PDF to build".
- The PHARMA project thread (Chrome + Wikipedia) BUILDS: renders the PDF, fixes layout, adds new photos, checks facts, pushes, sends the PDF to Anmol.
- Anmol just says "build" in the PHARMA thread; it reads this file to see what is waiting. Only one place works on a question at a time.

## Done
Starting fresh (Anmol, 2026-12-19): nothing counts as done yet. Earlier rounds (GEN-B1-B6) were in the old format and will be redone; their files are kept only as format examples in questions/_old-format/.

| Date | Questions | Output | Notes |
|---|---|---|---|
| 2026-12-19 | GEN-A1 | /mnt/project-files/pyq-pharma-unit1/GEN-A1-sample.pdf (8 pages) | Approved by Anmol; also the long-question template (docs/FORMAT.md). |
| 2026-12-19 | GEN-A2 | Question file only (questions/pharma/unit1/GEN-A2.html); PDF to be built where Chromium runs | Test question, written in Claude Duet (no Chromium there). 7 pages + night page; layout checked only with WeasyPrint, so build and check it in Chrome before calling it done. Photos from the library only (Wikipedia not reachable there). New charts: clearance-rate-vs-conc, clearance-organs, css-two-clearances; sketches: sketch-clearance-def, sketch-cl-halflife. Waiting for Anmol's OK. |

## Next
Build GEN-A2's PDF and get Anmol's OK. Then the rest of PDF 1: GEN-A3 (+A5), A4 (+A8), A6, A7 (only when Anmol says go). Follow the long-question recipe in docs/FORMAT.md and copy questions/pharma/unit1/GEN-A1.html.
