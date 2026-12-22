# START HERE: pyq-notes

Anmol's study repo for 2nd-year MBBS (WBUHS, Phase II, exam about 1 March 2027): **pharmacology, pathology and microbiology** previous-year questions (PYQs), and a builder that turns full answers into landscape study PDFs. Any Claude (a project thread, a plain chat, an agent) can use it the same way.

## 0. Get the repo
If this folder isn't already on disk:
```
git clone --depth 1 https://github.com/Dr-Anmol/pyq-notes
# or, without git:
curl -L -o pyq-notes.zip https://codeload.github.com/Dr-Anmol/pyq-notes/zip/refs/heads/main && unzip -q pyq-notes.zip
```
It's public; no sign-in needed.

## How the work is split (22 Dec 2026)
| Job | Who | What Anmol says |
|---|---|---|
| **Write** question files (text, charts, sketches) and push them | Claude Duet, or any chat | "patho: write the next batch" |
| **Build**: collect the photos, make the PDF, check every page, send it | any Claude chat that can run code and reach Wikimedia; no project needed | "pharma: build the next batch" |

- "Next batch" = the first row in that subject's progress file with the right status: `to write` or `REDO` for writing, `READY TO BUILD` or `REBUILD` for building. If Anmol names a subject only, tell him the batch you are taking by its name and topics.
- **Two chats must not do the same batch.** Before starting, pull, change the row's status to `IN PROGRESS (write or build, date)`, and push that one line. If a row already says IN PROGRESS with today's or yesterday's date, take the next one.
- When finished, set the status (`READY TO BUILD`, or `BUILT date, PDF name, pages`) and push. This file, the profiles and the progress files are the only record: if a chat's memory says something else, the repo is right.
- **Pushing:** a chat can always download the repo. To push, it needs GitHub access to Dr-Anmol/pyq-notes with write permission (in Claude: add the repository with push access). If it can't push, give Anmol the PDF plus the changed files, and say so.
- **Merging a checked build (Anmol, 22 Dec 2026):** once a build is checked (the batch passes depth_check, the PDF builds with no overflow or missing image, and every page has been looked at), the chat that built it merges its own work into main itself: push to main, or open a pull request and merge it. Don't ask Anmol to approve or merge it. This covers checked build work only (the batch's files, photos, charts and its progress line). If main has moved on, merge main in first and keep the other chat's changes.

## 1. Read the shared style, then the subject's folder
subjects/STYLE.md applies to ALL subjects (simple explanations, average-student answers, ★ top 3, detail over time).

| Subject | Profile (PDF recipe) | Teaching instructions | Reference files | Bank |
|---|---|---|---|---|
| Pharmacology | subjects/pharma/PROFILE.md | subjects/pharma/TUTOR.md | subjects/pharma/reference/ | banks/text/pharmacology_pyq.md |
| Pathology | subjects/patho/PROFILE.md | subjects/patho/TUTOR.md | subjects/patho/reference/ | banks/text/pathology_pyq.md |
| Microbiology | subjects/micro/PROFILE.md (draft: don't write yet) | (to come) | (to come) | banks/text/microbiology_pyq.md |

Never mix subjects in one PDF. Use another subject's bank only for a one-line cross-link ("🔗 Patho asks this as HAEM-A3"). Codes repeat across subjects, so prefix another bank's ID ("Patho CVS-A3").

## 2. Where we are
One progress file per subject: progress/pharma.md, progress/patho.md, progress/micro.md. Each says what's done and what comes next. Update the subject's file after every delivered PDF.

## 3. Build a PDF
0. Read docs/DEPTH.md (depth bar and the four rules).
1. **Pathology:** start from the patho models listed in subjects/patho/PROFILE.md. **Other subjects:** start from the approved model for the question type (questions/pharma/unit1/GEN-A1, GEN-B1, GEN-C1 or GEN-D1.html): copy its page plan to questions/<subject>/unit<N>/<ID>.html and write the new question into it, keeping its number of charts and photos (questions/_TEMPLATE-explain-why.html is an older, thinner skeleton: don't start from it), following docs/FORMAT.md and the subject's PROFILE.md.
2. Photos come FIRST (see "Photos are never dropped for speed" in section 4): `python3 tools/photos.py find WORD` (library first), `article "Topic"`, `category "Topic"` (best for specimens), `search "words"`, `batch FILE.tsv`, `get KEY "File:..." WIDTH --tags .. --desc ..`. Check every new photo on a contact sheet (`sheet KEYS -o sheet.png`) before using it.
3. `python3 build.py questions/<subject>/unit1/A.html ... -o out/NAME.pdf --preview`. Exit code 2 = overflow or missing image (the page is named). Look at out/preview/*.png.

Needs: Python 3 + PyYAML; Node + Playwright with Chromium (or Python Playwright: build.py falls back to render.py); the Inter font if possible; network to commons.wikimedia.org, en.wikipedia.org and upload.wikimedia.org for new photos.

## 4. Rules that always apply
- **Depth over count (Anmol, Dec 2026):** no time or token limit. Read docs/DEPTH.md before writing any question: start from the approved model for the question type (patho: subjects/patho/PROFILE.md; others: GEN-A1 long, GEN-B1 explain why, GEN-C1 mechanism, GEN-D1 short note), never from the last file written, and run `python3 tools/depth_check.py` on every file (it also checks the viva, look-alikes, night-before and "Since" blocks); below the bar means not written and not pushed. Then check the fit with `build.py --placeholders`. Turn on the push guard once per clone: `git config core.hooksPath .githooks`.
- **Photos are never dropped for speed (Anmol, 22 Dec 2026).** Each PDF is the only one Anmol studies for that question (its night-before page is his last look before the exam), so it must be complete when he gets it. There is no second version to fix gaps in.
  1. **Photos first.** A chat that can reach Wikimedia collects the photos before writing. A writer that can't (Claude Duet) writes PHOTO NEEDED notes marked must or nice (docs/FORMAT.md), and the builder collects them before building. List every photo the PDF needs and mark each one *must-have* (he has to recognise it: a lesion, a sign, a slide, a specimen) or *nice-to-have* (background, e.g. gutka packets). Fetch them all as one batch.
  2. **Let the tool finish.** Wikimedia makes us wait, often a minute or two per photo. Give each command about 10 minutes and run it again if it stops. "NOT CHECKED" means Wikimedia did not answer. Only say "no free photo exists" after `article`, `category` and `search` have all really answered.
  3. **A must-have photo is never missing silently.** Work down this list until one step fills the gap: (a) another photo of the same thing, with an honest caption (e.g. dry gangrene of the toes from another cause, labelled as that); (b) other free medical photo sites (e.g. CDC PHIL, Wellcome Collection, open-access papers in PubMed Central or Open-i), checking the licence and writing the credit into library/photos.yaml; (c) a clear drawing, labelled as a drawing; (d) exact search words printed in that spot. Tell him about every replacement when you send the PDF.
  4. **A nice-to-have photo** that can't be found is simply left out.
  5. **Late finds** go into library/photo-wishlist.tsv and the library, for the next question on a related topic. Never ask him to download an old PDF again.
  6. Never lower the photo count, or swap a photo for a chart, because the site is slow. Look at every photo before using it: file names are sometimes wrong.
- Quote PYQs word for word with ID, ×N and years. Never invent a PYQ, year, count, page number, statistic, trial, approval, notification or brand. Items marked ADDED were never asked.
- Say "I'm not certain" when true. India facts carry ✓ searched / F file / ? not checked.
- Follow subjects/STYLE.md in every subject.
- Reference lines marked [memory] or [Oct file] are unchecked. Before such a number goes on a page, search it; then update that line in the reference file to [checked: source, date] and commit it.
- This repo is PUBLIC: never commit textbook PDFs, page scans or personal details.
