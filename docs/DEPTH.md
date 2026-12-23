# Depth bar for question files

**Not for microbiology** (Anmol, 23 Dec 2026): micro is short on purpose. Follow subjects/micro/PROFILE.md.

Anmol's rule (19–20 Dec 2026, his words): there is **no time or token limit**. Take as much time and as many tokens as a question needs. **Depth comes first, never the number of batches.** If a batch can't be done at full depth in one session, do fewer questions at full depth and say so.

## Why this file exists
On 19 Dec 2026 the answers got thinner batch by batch: GEN-A1 to A3 were about 1,800–2,000 words, the afternoon long batches fell to about 1,100–1,600 and the night batches to about 1,000. The causes: each new file was started from the last file written instead of from GEN-A1; nothing measured depth; the checks only looked at layout; and the writer aimed for the batch count.

## The four rules
1. **Start every question from the approved reference, never from the last file written.** Pathology has its own models: see subjects/patho/PROFILE.md. Pharma: long question (group A): open questions/pharma/unit1/GEN-A1.html (and GEN-A2). Explain why (group B): GEN-B1. Mechanism (C): GEN-C1. Short note (D): GEN-D1. These three were approved by Anmol on 20 Dec 2026 ("this is the level that I want") and set the visual standard in docs/FORMAT.md. For pharma follow subjects/pharma/PROFILE.md block by block, and use the reference files it names (06 roadmap for KDT8 chapter numbers; 07, 08, 10 for India and new-drug facts; 04 mnemonic engine).
2. **Meet the bar below**, measured by `python3 tools/depth_check.py FILE ...`. A file below the bar is not marked written and not pushed. Turn on the push guard once per clone: `git config core.hooksPath .githooks` (it refuses a push that adds a question file below the bar).
3. **Check content, not only layout.** After the build or backup print, read every page of at least one question per batch on a picture, and compare it side by side with the reference.
4. **Every batch report lists each question's counts next to the reference** (`python3 tools/depth_check.py --report FILES`): words, exam-answer words, charts, photo slots, tables.

## The bar (about 90% of the approved reference)
| Group | Reference | Words | Exam-answer words | Charts | Photo slots | Tables | Why-ladder rungs | "Where the analogy breaks" | "Since KDT8" line | Pages | Pages with no chart |
|---|---|---|---|---|---|---|---|---|---|---|---|
| A long | GEN-A1 (1,776 · 336 · 4 · 7 · 4) | 1,700 | 260 | 3 | 5 | 3 | 5 | yes | yes | not checked | not checked |
| B explain why | GEN-B1 (984 · 131 · 6 · 9 · 1) | 880 | 120 | 5 | 6 | 1 | 5 | yes | yes | 5 | 0 |
| C mechanism | GEN-C1 (1,202 · 137 · 6 · 9 · 2) | 880 | 120 | 5 | 6 | 1 | 5 | yes | yes | 5 | 0 |
| D short note | GEN-D1 (1,077 · 129 · 6 · 6 · 2) | 880 | 120 | 5 | 6 | 1 | 5 | yes | yes | 5 | 0 |

**Also required in every question since 22 Dec 2026** (Anmol: "add all these changes"): a `viva` box with 3 questions, look-alikes (the `alike` box or a look-alikes table), a `night:` line in the front matter (it fills the night-before page), and the "Since KDT8" / "Since Robbins" line in every group, explain why included. A `report` box (a lab report, a chart or a prescription to read) goes in wherever it fits; it isn't counted.

Photo slots count both `<photo>` blocks and `<!-- PHOTO NEEDED ... -->` notes (the builder fills those). Pages are the question's own pages (the night page is added by build.py). "Pages with no chart" counts pages that have neither a `<chart>` nor a `<sketch>`: for B, C and D every page needs one. Numbers are a floor, not a target: a question that needs more gets more. Padding to reach a number is not depth: every added line must teach something the exam answer or the explanation needs, and every chart must explain something.

B, C and D share one bar: all are 5–6 marks with the same page plan, so the bar is about 90% of the leanest of the three models (GEN-B1's words, GEN-D1's photos).

History: on 20 Dec 2026 Anmol rejected the first B/C/D samples (mostly text, 1 chart and 1–2 photos each: "use more graphs and more photos… more visuals") and approved v2. The old B bar (760 words, 1 chart, 1 photo) let text-heavy files pass; it was replaced the same day.

## Files below the bar
`python3 tools/depth_check.py --all` lists every question file with PASS or FAIL. On 22 Dec 2026, after the four new checks above were added, 115 of 198 pass: all 103 of Pharma Unit 1, CVS-A1 to A5 and the 7 patho models. The other 83 (Pharma Unit 2 and the first Unit 3 batch) are the thin version of 19 Dec: rewrite them from the models, never build them. progress/pharma.md marks them REDO.
