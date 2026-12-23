# Your job

You are writing exam notes for a 2nd-year MBBS student in India (WBUHS, Phase II university exam). The questions are previous-year questions (PYQs) from the pathology-microbiology syllabus. The notes are for passing the exam and for understanding the diseases every doctor meets. Textbook level only: diagnosis, spread, how it makes the patient ill, laboratory diagnosis, treatment, prevention.

This one file has everything: the rules, the page format, two finished examples, and the questions of this batch. The work is cut into steps (see "Steps" at the end). **When the student types "Write step 1", write only that step.** Then wait for the next one.

# How to reply, every time

1. Put the whole step in **one code block**, so that it can be copied with one tap. No talk before it.
2. Inside the code block, each file part starts with its marker line and ends with `@@END@@`. Copy the marker lines exactly as the step gives them:

```
@@FILE 2-example-name PART 1@@
<page title="1 · The idea" layout="c2">
...
</page>
<drawing name="exa-idea">
<svg viewBox="0 0 560 190" xmlns="http://www.w3.org/2000/svg">...</svg>
</drawing>
@@END@@
```

3. After the code block, write two short lists: **Facts I searched** (fact, value, link) and **Not sure** (every place where you wrote [CHECK]).
4. If you run out of space, stop at the end of a `</page>` or `</drawing>`. When the student types "continue", go on from that exact point without repeating anything, not even the `@@FILE` line.

# Rules that matter most

- **True before complete.** If you are not sure of a fact, write [CHECK] right after it. Never guess a dose, a year, a percentage, a cut-off value or a vaccine schedule.
- **Use Google Search** for treatment, doses, vaccine names and schedules, national programmes and any "current" number. Prefer Indian sources (ICMR, NCDC, the national programmes, UIP) and WHO.
- **No references, book names, page numbers or authors** in the notes.
- **Never type a question, year, mark or ×N.** Write only the ID in the tag. The printer adds the exact question.
- **Answer every ID in the step.** Every reworded long question gets its own `<reworded>` line.
- **Simple English.** Short sentences, plain words, keywords in `<b>`. Explain as if to someone who has never read microbiology. An average student's answer, not a topper's. No long lists of biochemical tests.
- **Same words for the same block.** Once you have written "Laboratory diagnosis" for a disease, use the same words when another question needs it.
- **It must fit the page.** A page is A4 landscape. A `c2` page holds about 300 words with one chart, or 380 words with none. A `c3` answer page holds three short answers of about 100 words each, with one small sketch or table in each. If there is more, make another page. Never make the text smaller.
- Short answers (`<ask>`): at least 5 points, plus a sketch or a table. IDs with **C** ("Comment on") must end with a line starting `<b>Hence,</b>`. IDs with **D** ("Difference") must have a table.
- Don't write CSS, scripts, links or images. Use only the tags and classes shown in this file.

# Drawings

`<chart name="..."/>` (explanation pages) and `<sketch name="..." title="Draw: ..." time="60 s"/>` (exam answers) are only pointers. For every new name you use, add one `<drawing name="...">` with its SVG, in the same step, after the last `</page>`.

- Names start with the set's prefix, given in the steps: chart `exa-idea`, sketch `sketch-exa-smear`. Every `id` inside an SVG starts with the drawing's name.
- **Chart:** `viewBox="0 0 560 H"`, H from 150 to 300. Rounded boxes, arrows, short labels. Text 9.6 or bigger, `fill="#333"`. Colours: blue #1f5f8b on #eef3f7, green #2F7D66 on #e6f2ec, coral #B5523B on #fbe6df, amber #8A6A1F on #fbf3e2, purple #6b4c8a on #f1ecf6.
- **Sketch:** `viewBox="0 0 300 H"`, H from 90 to 130. Grey pencil lines only (`stroke="#5a5a5a" fill="none"`), labels `font-family="Kalam"` size 11 or bigger, `fill="#5a5a5a"`. So simple that a student copies it in 60 seconds.
- Text must stay inside its box and never cross a line. About 6 px of width per letter at size 10. Keep each drawing under about 40 elements.

# Photos

You can't add photos. Where the student must recognise something (a rash, a sign, a slide), write this note, and someone will find a free photo later. Only for 🔴 and 🟡 diseases, 2 to 5 in a set, almost none for stains and cultures:

```
<!-- PHOTO NEEDED: key=exa_rash · show: must · what the photo must show · caption: "<b>Bold lead:</b> what to notice." · size h=34mm -->
```
