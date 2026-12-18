# Question file format and design language

One file per PYQ: `questions/<subject>/unit<N>/<ID>.html` (subject = pharma, patho or micro). Each question starts on a new page; the build numbers pages per question.

## Front matter (plain `key: value` lines, no quotes)

```
---
id: GEN-B7
label: Q7                      # right side of the running header
unit: 1
group: B                       # A long · B explain why · C mechanism · D short note
type: Explain why
marks: 5–6
question: In pharmacotherapeutics, children are not viewed as miniature adults.   # verbatim from the bank (typos kept; note them below)
pyq: ×1 · 2011 P1
priority: MUST | HIGH | ONCE | DUE
priority_note: topic "Modifying factors" ×2
kdt: KDT8 Ch 4 (factors modifying drug action)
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

## Page recipe: Explain why (5–6 marks) = 4–5 pages

1. **Idea** (`c121`): 🎯 one-line idea · analogy · where it breaks · 🧱 biology bridge | diagram (photo or chart) | 2–4 clinical/drug photos + one warn/rule box.
2. **Mechanism** (`c32` or `c2`): ⚙ mechanism chart (snippet or new SVG) + note | comparison table + uses.
3. **KDT8 facts** (`c3`): 📖 classification/table | photo + box | ⚠ adverse effects / precautions.
4. **Patient + India** (`c23` or `c3`): photos grid | 🩺 Indian patient story · What I tell the patient · What I monitor · Special groups · 🇮🇳 india box · 📌 upd box.
5. **Exam answer** (`c32`): exam card (≈250–350 words: bold reason line, 5–7 numbered points with drug examples, Draw:, Hence, Current status) | lock box · Check yourself box · self answers.

Merge pages 3–4 when the topic is small (GEN-B6 used 4 pages).

## Design language (do not restyle per round)

- A4 landscape 297 × 210 mm, white, Inter / Inter Display; body 9.6 pt; one accent blue `#1f5f8b`.
- Colour roles only in charts and small labels: mint `#2F7D66` therapeutic · coral `#B5523B` toxic/danger · amber `#8A6A1F` caution · grey neutral.
- Photos: real Wikimedia photos, rounded 1.2 mm, caption = **bold lead** + what to notice; credit added by build.
- Charts: hand-written SVG, schematic, labelled in place, caveat line under it. Keep text in clear space (labels at the side, not on curves).
- Minimal decoration: no gradients, shadows, card borders on everything, or fancy headers.
