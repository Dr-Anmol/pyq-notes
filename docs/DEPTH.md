# Depth bar for question files

Anmol's rule (19–20 Dec 2026, his words): there is **no time or token limit**. Take as much time and as many tokens as a question needs. **Depth comes first, never the number of batches.** If a batch can't be done at full depth in one session, do fewer questions at full depth and say so.

## Why this file exists
On 19 Dec 2026 the answers got thinner batch by batch: GEN-A1 to A3 were about 1,800–2,000 words, the afternoon long batches fell to about 1,100–1,600 and the night batches to about 1,000. The causes: each new file was started from the last file written instead of from GEN-A1; nothing measured depth; the checks only looked at layout; and the writer aimed for the batch count.

## The four rules
1. **Start every question from the approved reference, never from the last file written.** Long question (group A): open questions/pharma/unit1/GEN-A1.html (and GEN-A2). Explain why (group B): GEN-B1. Mechanism (C) and short note (D): GEN-B1 until Anmol approves a C and a D sample. Follow subjects/pharma/PROFILE.md block by block, and use the reference files it names (06 roadmap for KDT8 chapter numbers; 07, 08, 10 for India and new-drug facts; 04 mnemonic engine).
2. **Meet the bar below**, measured by `python3 tools/depth_check.py FILE ...`. A file below the bar is not marked written and not pushed. Turn on the push guard once per clone: `git config core.hooksPath .githooks` (it refuses a push that adds a question file below the bar).
3. **Check content, not only layout.** After the build or backup print, read every page of at least one question per batch on a picture, and compare it side by side with the reference.
4. **Every batch report lists each question's counts next to the reference** (`python3 tools/depth_check.py --report FILES`): words, exam-answer words, charts, photo slots, tables.

## The bar (about 90% of the approved reference)
| Group | Reference | Words | Exam-answer words | Charts | Photo slots | Tables | Why-ladder rungs | "Where the analogy breaks" | "Since KDT8" line |
|---|---|---|---|---|---|---|---|---|---|
| A long | GEN-A1 (1,776 · 336 · 4 · 7 · 4) | 1,700 | 260 | 3 | 5 | 3 | 5 | yes | yes |
| B explain why | GEN-B1 (839 · 131 · 1 · 1 · 1) | 760 | 120 | 1 | 1 | 1 | 5 | yes | no |
| C mechanism | provisional: GEN-B1 | 760 | 120 | 1 | 1 | 1 | 5 | yes | no |
| D short note | provisional: GEN-B1 | 760 | 120 | 1 | 1 | 1 | 5 | yes | no |

Photo slots count both `<photo>` blocks and `<!-- PHOTO NEEDED ... -->` notes (the PHARMA thread fills those). Numbers are a floor, not a target: a question that needs more gets more. Padding to reach a number is not depth: every added line must teach something the exam answer or the explanation needs.

C and D bars are provisional (same 5–6 marks as B). Replace them when Anmol approves a mechanism and a short-note sample.

## Files below the bar
`python3 tools/depth_check.py --all` lists every question file with PASS or FAIL. On 20 Dec 2026, 12 of 193 passed. The redo goes in plan order, one batch at a time, when Anmol asks; see progress/pharma.md.
