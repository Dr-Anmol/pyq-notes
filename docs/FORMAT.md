# Question file format and design language

One file per PYQ: `questions/<subject>/unit<N>/<ID>.html` (subject = pharma, patho or micro). Each question starts on a new page; the build numbers pages per question.

## Front matter (plain `key: value` lines, no quotes)

```
---
id: GEN-B7
label: Q7                      # right side of the running header
unit: 1
group: B                       # pharma: A long · B explain why · C mechanism · D short note. patho: A long · B comment on · C answer the following · D short note
type: Explain why
marks: 5–6
question: In pharmacotherapeutics, children are not viewed as miniature adults.   # verbatim from the bank (typos kept; note them below)
pyq: ×1 · 2011 P1
priority: MUST | HIGH | ONCE | DUE
priority_note: topic "Modifying factors" ×2
kdt: KDT8 Ch 4 (factors modifying drug action)
ref: Robbins 11e Ch 3 · Inflammation and Repair           # patho/micro textbook line (shown like kdt; use either or both)
night: keywords viva                                      # needed in every question: repeats the Lock-it-in keywords and the viva box on the night-before page. Add the word `right` (night: keywords viva right) when there is only one sketch, so the viva fills the right side. Use `night: viva` when the left side would overflow (long questions)
note: Paper prints "..." = ...                             # optional
---
```

## Pages

```
<page layout="c121"> ... </page>                       first page: title block is added automatically
<page title="Mechanism" layout="c32"> ... </page>      later pages: title goes in the running header
```

Layouts (columns of the page body): `c2` 1:1 · `c3` 1:1:1 · `c32` 1.25:1 · `c23` 1:1.3 · `c121` 1:1.15:1.
Inside, each column is `<div class="col"> ... </div>`.

## Components

| Write | Gives |
|---|---|
| `<photo key="cush_face" h="52mm">Caption with <b>bold lead</b>.</photo>` | Image from `library/photos/` + caption + credit added automatically. Options: `fit="contain"` (diagrams, keep whole image), `pos="center 30%"` (crop focus), `credit="no"`. |
| `<div class="ph2"> <photo…> <photo…> </div>` | 2 photos side by side (`ph3` for 3). |
| `<chart name="therapeutic-window"/>` | Inline SVG from `snippets/svg/`. Reuse or copy one to make a new chart. |
| `<h2>🎯 …</h2>` `<h3>…</h3>` | Section and sub-heading (one emoji max per h2). |
| `<span class="k">term</span>` | Bold key term. |
| `<div class="rule">` | Blue side rule: key point. |
| `<div class="warn">` | Coral side rule: danger, contraindication, exception. |
| `<div class="india">` | 🇮🇳 India box (status lines with ✓ searched / F file 07 / ? not checked). |
| `<div class="upd">` | 📌 KDT8 → now / since KDT8 box. |
| `<div class="box">` | Thin bordered box (definitions, mini facts). |
| `<div class="grid4"><div class="box"><b>Title</b>text</div>…</div>` | 2-column fact tiles. |
| `<table>` | Plain table; first column `class="k"` for bold labels. |
| `<p class="note">` | Small grey caveat line ("Schematic", "Approximate ranges"). |
| `<div class="exam"><div class="hd">ID · ×N (years) · Group · marks · priority</div><h2>Question</h2><p class="reason"><u>Reason:</u> …</p><ol>…</ol><div class="draw"><b>Draw:</b> …</div><p><b>Hence</b> …</p></div>` | Exam answer card. |
| `<div class="lock">` | 🔁 Lock it in. |
| `<div class="self" style="margin-top:auto">` | Self-check answers pinned to the bottom of the last page. |
| `<div class="col vsum"><chart …/><div class="kws"><kw sub="one line">Keyword</kw>×3</div></div>` | Page-1 visual summary: 1 picture + 3 numbered keywords. |
| `<ladder top="Exam line: …" bottom="Biology: …"><rung q="Why …?">answer</rung>×4–5</ladder>` | Why-ladder: exam sentence down to biology, coloured rungs. |
| `<skeleton total="≈23 min" label="for 15 marks"><step t="2 min">Define</step>…</skeleton>` | Skeleton strip with time targets. Put it first inside the exam page: it spans the full width. |
| `<div class="pen"><div class="hd">ID · ×N (years) · Group · marks · priority</div><h2>Heading</h2><p>…</p></div>` | Handwritten exam answer: black-pen headings, blue-pen content (Kalam font). Tables inside: black header, blue entries. `<span class="star">★</span>` marks a top-3 point. |
| `<sketch name="sketch-…" title="Draw: …" time="60 s"/>` | Pencil diagram the student can copy in about 60 s (SVG in `snippets/svg/`, grey strokes, Kalam labels). |
| `<top3><li>…</li>×3</top3>` | ★ Top 3: if you remember only these. |
| `<xlink subj="Micro" id="GM-C18" n="×1 · 2014 P1" why="how it links">exact question text</xlink>` | Cross-subject link: ID + exact question + one line on the link. |
| (automatic) | 🌙 Night-before page: build.py adds one right after each question (Q1, its night page, Q2, its night page…): skeleton and ★ top 3 on the left, the first two `sketch`es drawn big on the right (a third one goes under the top 3 on the left). |
| `<div class="viva"><div class="t">🩺 Viva: the examiner's next three questions</div><ol><li><b>Question?</b> <span class="a">answer</span></li>×3</ol></div>` | 3 viva follow-ups, in EVERY question of every subject. Best place: the exam page, after Lock it in; if there is no room, a teaching page. Don't repeat the Check yourself questions. |
| `<div class="report"><div class="rh">🧪 Report to read · who</div><table>…<td class="hi">high ↑</td>…</table><p class="read"><b>Read it:</b> abnormal → pattern → mechanism → diagnosis → next test</p></div>` | A report to read in order: lab, FNAC or biopsy (patho); drug level, INR, potassium, ICU chart or numbers to work out (pharma). `td.hi` coral, `td.lo` blue. Give the reference range in the row. For a **prescription to read** (pharma) use the heading `💊 Prescription to read · who`, one row per line of the prescription with the wrong line in `td.hi`, and start the last line with `<b>What is wrong:</b>`. Use it wherever it fits, on a teaching page, never on an exam page. |
| `<div class="alike"><div class="t">⚖ Look-alikes and the decider</div><p><b>A vs B:</b> decider</p>×2–4</div>` | Look-alikes with the one fact that separates them, in EVERY question (drug pairs or disease pairs in pharma). A look-alikes table in a long question counts too. |
| `<div class="ph2"><chart name="narrow-chart"/><div class="col"><photo…><photo…></div></div>` | A narrow chart (viewBox width ~270) beside two stacked photos in a half-page column. A 340-wide chart on its own would be drawn at full column width, too big. |
| `<div class="ph2"><sketch …/><div>pen text</div></div>` (inside `pen`) | Sketch beside its text, to save height on a crowded exam page. |

## Visual standard (all subjects; approved by Anmol 20 Dec 2026)

Anmol rejected text-heavy pages ("use more graphs and more photos… more visuals") and approved the v2 samples: "this is the level that I want". This applies to every subject (pharma, patho, micro) and every question type.

- **A graph or chart on every page** for explain why, mechanism and short notes. The exam page counts its pencil `sketch`. **Long questions: not a hard and fast rule** (Anmol, 20 Dec 2026: "when you think more charts can help, add them; when they won't help, leave them out"): put a chart where it explains something (a classification, mechanism, flow, comparison, a patient's case), and never add one just to fill a page.
- **Explain why, mechanism and short note: 4–6 charts and 6–9 photo slots per question.** A long question carries at least as many.
- **Kinds of chart that worked:**
  - Drug level against time, with a pale therapeutic-window band, numbered callouts instead of crowded labels, and "Schematic, not real data" under it.
  - Organ or body maps: which organ changes which drug.
  - Problem → fix pairs drawn as a chart, not a list.
  - The patient's case as a flowchart.
  - A do's and don'ts chart for counselling.
  - Comparison bars, for example a drug alone, with an inhibitor and with an inducer.
- **Photos:** clinical photos first, then the drug or pack, how it is used, and explain-the-idea photos (the thalidomide story, a sea-sickness cartoon). Two or three sit side by side in `ph2` or `ph3`. Check every new photo on a contact sheet.
- **Chart style:** viewBox width about 560 for a half-page column, about 470 in `vsum`, about 440–460 for the narrow column of `c23`/`c32`, about 340 for a `c3` column (a wider viewBox in a narrow column prints the text too small). `tools/chartkit.py` makes flowcharts, trees and problem→fix charts in this style. Colours: green #2F7D66 (therapeutic), coral #B5523B (toxic), blue #1f5f8b, amber #8A6A1F, purple #6b4c8a; pale bands #e6f3ee and #fbe9e5. Marker and gradient ids must be unique across the whole PDF, because charts are inlined.
- **Photo sources:** library, then open-access papers and iNaturalist (fast), then Wikimedia for everything still missing (START.md, section 3). Joined pictures from a paper: keep one with `--crop`. From Wikimedia, fetch standard thumbnail widths only (330, 500, 960). Originals and odd widths are refused (429/400). tools/photos.py already does this.

## Page recipe: Explain why, Mechanism, Short note (5–6 marks) = 5 pages + night page

Pharma models (approved 20 Dec 2026; patho has its own, listed in subjects/patho/PROFILE.md): `questions/pharma/unit1/GEN-B1.html` (explain why), `GEN-C1.html` (mechanism), `GEN-D1.html` (short note). Start every B, C or D file from its model, never from an older file.

1. **Idea** (`c121`): 🎯 one-line idea · analogy · where it breaks · 🧱 biology line | `vsum` chart + 3 `kw` | 2 photos (`ph2`) · rule or warn box · "Also asked on this topic" box (exact wording) · `xlink`.
2. **Why-ladder + biology** (`c2`): `ladder` (5 rungs) + a rule box or table | the main mechanism chart + 2 photos.
3. **The core facts, drawn** (`c2`): a drug-level graph or comparison chart · the KDT8 table | a second chart + 2–3 photos + warn box (limits, adverse effects). A topic with more to show takes 2 charts on one side.
4. **Patient + India + what's new** (`c2`): 🩺 patient box (What I tell the patient / What I monitor) · case flowchart or counselling chart · 🇮🇳 india box (✓ / F / ?) · 📌 Since KDT8 | special-groups or comparison table · photos · the night-page `sketch` if there is a second one.
5. **Exam answer** (`c32`): `skeleton` · `pen` answer sized to the type (explain why: reason line + 3–5 numbered steps + conclusion; mechanism: drug → target → step → cell → result flow + one use; short note: 6–8 headed points) with a `sketch` | `top3` · lock · viva · Check yourself · self answers.

Look-alikes and a report or prescription to read go on pages 2–4, wherever there is room.

## Page counts and marks (decided 2026-12-19; B, C, D updated 2026-12-20)

| Type | Marks | Pages (+ night page) |
|---|---|---|
| Long (A) | 15 (show the paper's split, e.g. 3+4+3, when the bank gives one) | 6–7 |
| Explain why (B) | 5–6 | 5 |
| Mechanism (C) | 5–6 | 5 |
| Short note (D) | 5–6 | 5 |

Mechanism and short notes were 3 pages until 20 Dec 2026; they grew to 5 to hold the charts and photos Anmol asked for.

## Which questions get pages

- Only the "to prepare" questions: each lead in the bank. A reworded repeat ("Same question, other wording") never gets its own pages.
- Page 1 of the lead prints every other wording under it: exact text, ID, year and marks split.
- If a rewording asks a part the lead doesn't (GEN-A5 adds first-pass metabolism to GEN-A3), add a heading for it in the teaching and in the pen answer, marked "for GEN-A5".
- Same-topic questions from other groups (e.g. GEN-D8 and GEN-D35 under GEN-A1) go in the "Also asked on this topic" box with their exact wording. They still get their own FULL pages when their group comes up, even if a long answer already taught the topic: Anmol may study groups out of order, and the repeat works as revision.

## Page recipe: Long question (15 marks) = 6–7 pages + night sheet

Model file: `questions/pharma/unit1/GEN-A1.html`. Style rules: `subjects/STYLE.md`.

1. **Idea** (`c121`): verbatim question header · 🎯 idea · analogy · where it breaks | `vsum` (chart + 3 `kw`) | 2 photos · "Also asked" box (IDs + exact wording) · `xlink`.
2. **Why-ladder + biology** (`c2`): `ladder` (5 rungs) | 🧱 biology bridge + mechanism chart.
3. **KDT8 facts** (`c3`): classification table in KDT8 order | photos + box | ⚠ look-alikes table + warn/rule.
4. **Second part of the question** (`c32`): its chart, analogy, photo | table + upd box + comparison chart.
5. **Patient + India** (`c23`): photos + box | 🩺 patient · tell · monitor · special groups · 🇮🇳 india · 📌 since KDT8.
6. **Exam answer 1** (`c2`): `skeleton` (full width) + `pen` columns, a `sketch` in each.
7. **Exam answer 2** (`c2`): `pen` (importance, difference table, Hence) | `top3` · lock · viva · Check yourself · self answers.

The pen answer covers every part the question asks, written as an average student would: plain words, numbered points, examples, a diagram. About 3–4 handwritten pages.

**Pathology long question** (approved model `questions/patho/unit1/GP-A3.html`, 22 Dec 2026, 11 pages + night page): 1 idea (`c121`) · 2 why-ladder + normal first · 3 part (a) · 4–6 part (b) (vascular; cellular I; cellular II) · 7–8 part (c) · 9 patient + report + look-alikes + India + since Robbins · 10–11 exam answer (one heading per part, marks split from the bank in the skeleton). One page per marked part, more for the biggest part. Microscopy brief; mechanism charts and clinical photos first.

## Disease sets (microbiology; added 23 Dec 2026 with sample M1)

Micro teaches one disease, then answers all its questions, so its files are different. Rules on what goes in: subjects/micro/PROFILE.md. Model, approved by Anmol on 23 Dec 2026: `questions/micro/M1/`. One file per disease or topic, `questions/micro/M<n>/<k>-<name>.html`; all files of a PDF are built together, in order:

`python3 build.py questions/micro/M1/*.html -o out/Micro-M1.pdf --preview`

A file with a `set:` line in its front matter is a disease set. Pharma and patho files have none and build exactly as before; don't mix the two kinds in one PDF.

```
---
set: Malaria            # name printed on every page
subject: micro
pdf: M1
size: must              # must (🔴) · less (🟡) · exam (⚪)
ids: BSI-A1 BSI-A7 …    # its lead questions, in the order of the PDF plan
---
```

**Never type a question, year, ×N, mark or priority.** The builder copies them from banks/text by ID (spelling mistakes included), and stops with an error if a lead, or a reworded long question, has no answer in the file. It also refuses (exit code 2) a short answer with fewer than 5 points, no sketch or table, a "Comment on" without "Hence, …", or a difference without a table.

| Tag | What it makes |
|---|---|
| `<spot>…</spot>` | Goes on page 1, left side ("Spot the disease": clue table, look-alikes). The right side, "What is inside" with page numbers, makes itself. Use `<table class="clue">`. |
| `<page title="…" layout="c2">…</page>` | One page. `c2` two columns, `c3` three (short answers), `c32` wide + narrow. Put each column in `<div class="col">`. |
| `<ask id="GM-B7" keys="word · word">…</ask>` | One short answer: header, exact question (short rewordings listed under it), the pen answer, and a "Must-write" line of key words at the bottom. Three fit on a `c3` page. |
| `<askhead id="BSI-A1"/>` | Header and exact question only, for a long question. Follow it with `<div class="pen">`. |
| `<bk n="4">Laboratory diagnosis</bk>` | Numbered building-block heading inside the pen answer. |
| `<reworded id="BSI-A8" write="1 2 3 4 6">note</reworded>` | A long question's rewording: its exact text, then "Write ①②③④⑥" and a short note (diagnosis, what to end with). |
| `<lab sample="…" see="…" grow="…" test="…"/>` | The four lab boxes: Sample → See it → Grow it → Test it. Simple tags such as `<b>` work inside; no double quotes. |
| `<lastlook><div class="col">…</div></lastlook>` | Columns for the PDF's one "Last look" page (three columns in all, shared by the sets). |

Every other block works inside (`<photo>`, `<chart>`, `<sketch>`, `<ladder>`, `<skeleton>`, `<top3>`, `.rule`, `.warn`, `.box`, `.alike`, `.india`, `.note`, `.self`).

**Page plan of the model (19 pages, 20 questions):** 1 spot + contents · 2-6 malaria explained (idea and why-ladder; life cycle and fever graph; why it kills; look-alike parasites, relapse; doctor's page: test, treat, prevent) · 7-8 long question 1 in blocks 1-8 · 9 its six rewordings · 10-11 long questions 2 and 3 · 12-14 eight short answers, three to a page, then the close · 15 culture media in half a page + first answer · 16-18 eight answers + close · 19 last look.

## Photo-needed notes (written where no photo can be fetched)

A writer that can't reach the photo sites (Claude Duet) leaves an HTML comment in the question file where a new photo belongs, instead of a `<photo>` tag. Start "show:" with **must** (he has to recognise it) or **nice** (background). In older notes without the word, a sign, lesion, ECG, smear or device he must recognise is a must; strips, packs and plants are nice:

```
<!-- PHOTO NEEDED: key=nebuliser · show: must · what the photo must show · caption: "<b>Bold lead</b>: what to notice." · size h=34mm -->
```

The chat that builds the PDF lists every open note (`python3 tools/photos.py needs FILES`), finds a matching free photo for each (START.md, section 3: `papers`, `nature`, then Wikimedia; then `batch` or `get`, then a contact sheet), and replaces the comment with `<photo key="KEY" h="SIZE">caption</photo>`. If no suitable free photo exists, follow the four steps in START.md section 4 for a must-have photo; leave out a nice-to-have one only when every source has answered, and delete its comment. build.py stops with exit code 2 while a note is still open. The comment never contains a real `<photo` tag, because build.py would try to load it.

**Check the fit before the photos exist:** `python3 build.py FILES -o /tmp/test.pdf --placeholders` draws a grey box of the right size for every PHOTO NEEDED note. A writer runs it before pushing, so the builder doesn't meet an overflowing page. Two photos one under the other take much more height than two in a `ph2`. Never deliver a PDF built with `--placeholders`.

## Design language (do not restyle per round)

- A4 landscape 297 × 210 mm, white, Inter / Inter Display; body 9.6 pt; one accent blue `#1f5f8b`. Fonts are bundled in `template/fonts/` (Inter, Kalam; OFL licences there).
- Exam answers: Kalam, black pen `#1a1a1a` headings, blue pen `#1c3d9c` content, pencil `#5a5a5a` diagrams.
- Colour roles only in charts and small labels: mint `#2F7D66` therapeutic · coral `#B5523B` toxic/danger · amber `#8A6A1F` caution · grey neutral.
- Photos: real, freely licensed photos, rounded 1.2 mm, caption = **bold lead** + what to notice; credit added by build.
- Charts: hand-written SVG, schematic, labelled in place, caveat line under it. Keep text in clear space (labels at the side, not on curves).
- Chart text must print at 6 pt or more. That means font-size 9.6 or more with viewBox width 560 (half page), 400 (`vsum`) or 270 (half of a `ph2`), and 11 or more with width about 236 for a pencil sketch beside pen text. No text on a box edge; label lines end on the thing they name.
- Minimal decoration: no gradients, shadows, card borders on everything, or fancy headers.
