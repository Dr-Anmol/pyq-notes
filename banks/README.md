# pyq-pdf

This repo holds the user's previous-year questions (PYQs) and the builder for their Casebook PYQ study PDFs. Each PDF covers one subject and one block, on 1440×1080 landscape boards.

Read this repo only when the user asks for PYQs, for example "pathology, haematology, PYQ".

The design comes from a separate repo, Dr-Anmol/make-pdf-kit: fonts, colours, components, `render.py`, `qa.py` and `contact.py`. Nothing from it is copied here, so design changes there reach PYQ PDFs too. Chapter PDFs (the make-pdf skill) never touch this repo.

## Subjects never mix

Each subject is its own folder, with its own files and its own IDs.

| Folder | Status |
|---|---|
| `pathology/` | ready: 513 questions, 15 chapters, 4 blocks; all 4 blocks curated |
| `pharmacology/` | ready: 490 questions (435 to prepare), 13 chapters, 5 blocks; all 5 blocks curated |
| `microbiology/` | ready: 446 questions (353 to prepare), 12 chapters, 4 blocks; all 4 blocks curated |

Each subject's README lists its chapters, blocks and extraction notes. The original PYQ PDFs of microbiology and pharmacology are kept in `<subject>/source/`.

A request names the subject first, for example "pharmacology, CVS". Build from that folder only. Never read, merge or link another subject's files.

## Text banks

`text/<subject>_pyq.md` is a readable bank of each subject for Claude Projects: every question verbatim, repeats folded, times asked, years, topic rankings and a paper index. `export_text.py` writes them from the JSON with the same counting code as the PDFs. Run `python3 export_text.py` after any change to a subject's JSON, and commit `text/` with it. The builder never reads `text/`. See `text/README.md`.

## Build

```
git clone --depth 1 https://github.com/Dr-Anmol/make-pdf-kit /home/claude/make-pdf-kit
git clone --depth 1 https://github.com/Dr-Anmol/pyq-pdf /home/claude/pyq-pdf
cd /home/claude/pyq-pdf
python3 build.py <subject> <block or chapter> [--png] [--out file.pdf] [--work dir] [--kit dir]
python3 build.py pathology general --png
python3 build.py pathology kidney --png
```

The builder looks for the kit in this order:

1. `--kit`
2. `$MAKE_PDF_KIT`
3. a `make-pdf-kit` folder next to this repo
4. `/home/claude/make-pdf-kit`

The build measures every card in Chromium, pages the cards into balanced two-column boards, renders with the kit's `render.py`, then runs `qa.py`. It stops with an error in three cases:

- the block's topic map does not hold every question exactly once;
- a question card is missing or appears twice;
- a page number is left in a REF.

It must end with `QA: … 0 errors`. Then view every PNG at full size.

Blocks and chapters are listed in `<subject>/blocks.json`. A chapter name ("kidney", "liver", "CVS") builds that chapter alone; its curated file is `topics/<chapter code in lower case>.json`.

Several chapters can go in one request, joined by `+`, `,`, `&` or `and`, e.g. `python3 build.py pathology breast + skin + bone`. If the list matches a block, the block's file is used. Otherwise the curated file is `topics/<codes in lower case joined by ->.json`, e.g. `topics/br-skin-bone.json`.

`--topics file.json` builds from another curated file. It is for layout tests only.

## Layout

There are two layouts. The builder picks one automatically; set `"layout": "groups"` or `"chapters"` in the curated file to override.

**By groups** is used for one chapter with 60 or more questions (General Pathology, Haematology):

- a night opener for each of Groups A–D, then that group's questions;
- side tabs: MAP · GROUP A–D · ANALYSIS · LAST NIGHT.

**Chapter by chapter** is used for several chapters (a bundle such as Systemic 1 or Systemic 2, or a list), or for one small chapter:

1. **Shared front, once:** cover, how to read, the whole-subject table, the topic tables, and one mind map with each chapter as a block.
2. **Then each chapter in order.**
   - **Openers.** A chapter with 12 or more questions gets its own night opener, listing its most-asked topics. Neighbouring chapters under 12 questions share one opener and flow on together.
   - **Headings.** Each question page is titled with its chapter(s), e.g. "Kidney 2 OF 4". On shared pages, a dark strip opens each chapter. A yellow GROUP strip opens each group (A, B, C, D) inside its chapter.
   - **Side tabs.** The tabs list the chapters; a page holding two chapters lights both.
3. **Analysis, once at the end:** most and least asked, trends, gone quiet and hot now, differences, links, added questions and the night-before top 15. Items are tagged by chapter through their IDs, colours, and the chapter code in bar labels.

**Curating a bundle.** Give each chapter one area (section), or several for a big chapter. Each area gets its own colour; there are 8 colours. In the mind map, each chapter is a block.

**Very long questions.** A card taller than a column keeps the question and as many versions as fit. The other versions follow at once in CONTINUED cards.

**Long look-alike lists.** More than 9 look-alikes get their own page or pages, in three columns.

**Few difference questions.** With 8 or fewer, the differences board shows bigger cards in two columns, each listing every version in its own words with its paper.

**Many difference questions.** A board holds at most 24 small cards. With 25 to 32, the 8 least asked move to a last board of big cards; past 32, the boards hold 24 each.

**Group names** come from each subject's `questions.json` (microbiology: short notes, comment on, differences; pharmacology: explain why, mechanism of action, short notes), so every board names the groups the way that subject's papers do.

## Files of a subject

**`questions.json`** holds every question, verbatim.

- `chapters`: each chapter's code and title, with groups A–D listing their IDs in PDF order.
- `questions`: every question, keyed by ID.

IDs take the form `<chapter code>-<group letter><number in the PDF>`, for example `GP-B10`. Each question has these fields:

- `stem`, `hint`, `marks`, `subs`: the PDF's exact words. Sub-parts are in `subs`; `[= …]` marks a typo note.
- `sessions`: a list of `{label, year, paper, supple}`. A "Supple" label is an undated supplementary question; "No year" means none was printed.
- `topics`: the red topic references, with page numbers removed. `sub_topics` holds the same for a sub-part.
- `ref_raw`: the original red text. It is never shown in a PDF.
- `fits`: the chapter the topic really belongs to.

**`merges.json`** records which questions are repeats.

- `clusters` lists questions folded into one, always inside one chapter and one group. The first ID is the lead.
- A `plain` cluster uses `also`; a `case` cluster uses `add` and `stems`.
- `close_calls` lists look-alike questions deliberately kept apart, each with the reason.

**`blocks.json`** lists the blocks (key, title, chapters, aliases) and each chapter's aliases.

**`topics/<block>.json`** is the curated content for one block. See `pathology/topics/general.json` for an example. It holds:

- **Front matter:** `title`, `meta`, `cover` and `chapters`, plus an optional `layout` (`groups` or `chapters`).
- **Year settings:**
  - `recent_from`: the year the RECENT mark and the yellow columns start.
  - `overdue_before`: a topic that came at least twice in dated papers, but not since this year, counts as gone quiet.
  - `hot_from`: the first year counted as hot now.
  - `early` and `late`: the two periods for the trends table.
- **`sections`:** the areas in study order, each `{key, n, title, short, colour, topics:[{key, title, short, ids}]}`. Colours: sand, apricot, mint, sky, lilac, butter, rose, grey. Every ID of the block appears exactly once.
- **`mindmap`:**
  - `rows`: a three-column grid. `a+b` stacks two areas; `key:2` spans two columns.
  - `node_cols`, `outside`.
  - `links`: each has `from`, `to`, `a`, `b`, `why`, `bend` and an optional `lane` (L or R).
- **`families`:** links between questions, each `{title, colour, why, rows:[[{ids, label}]], joins}`. Each join is `then` or `new`.
- **`bridges`:** `{here, there, note}` pairs linking this block's questions to other chapters.
- **`differences`:** every "X vs Y" question, as `{a, b, ids, parts}`.
- **`missing`:** about 10 important questions that were never asked, each `{q, section, why}`. They appear as ADDED, and every `why` must be checkable against the data.
- **`top`:** `{rule, flagship:{topic: [lead ID, [same-topic IDs]]}, n, next}`. The ranking comes from the data: times asked first, then the most recent year.
- **`group_a`:** `{archetypes, pattern, marks_labels, notes}`, used when the block has case questions.
- **`insights`:** `{h, t}`. `t` may use `{placeholders}` from the computed stats, such as `{sec_neo}`, `{recent_n}`, `{y2024all_n}`, `{p1_dated}` and `{supple_topic_repeat}`. No number is written by hand.

## Rules for every PYQ PDF

- Show every question in its exact words. A merged question shows its lead in large type, with every other version below in small type, each with its own ID and paper.
- Give no answers anywhere.
- Remove page numbers but keep topic references.
- Mark every added question ADDED, so it never looks like a previous-year question.
- Every claim in the analysis text must be true of the data, and its numbers must come from the stats.

## Adding a subject (its PYQ PDF arrives)

1. **Extract** with pdfplumber, colour by colour: black is the question, red is a topic or page reference, olive is the supplementary tag. Keep every word, and check against `pdftotext`.
2. **Assign IDs** per chapter and group, in PDF order. Write `questions.json` in the schema above.
3. **Find repeats** (90% or more the same), only inside one chapter and one group. Write `merges.json`, including the close calls with their reasons. Then verify:
   - every ID appears once;
   - the number of exam appearances is unchanged;
   - no merge crosses a group.
4. **Finish:** write `blocks.json`, then curate `topics/<block>.json` for the block the user asked for. Build, run QA, and commit.
