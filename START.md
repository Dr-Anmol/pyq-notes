# START HERE: pyq-notes

Anmol's study repo for 2nd-year MBBS (WBUHS, Phase II, exam Feb 2027): **pharmacology, pathology and microbiology** previous-year questions (PYQs), and a builder that turns full answers into landscape study PDFs. Any Claude (a project thread, a plain chat, an agent) can use it the same way.

## 0. Get the repo
If this folder isn't already on disk:
```
git clone --depth 1 https://github.com/Dr-Anmol/pyq-notes
# or, without git:
curl -L -o pyq-notes.zip https://codeload.github.com/Dr-Anmol/pyq-notes/zip/refs/heads/main && unzip -q pyq-notes.zip
```
It's public; no sign-in needed.

## 1. Read the shared style, then the subject's folder
subjects/STYLE.md applies to ALL subjects (simple explanations, average-student answers, ★ top 3, detail over time).

| Subject | Profile (PDF recipe) | Teaching instructions | Reference files | Bank |
|---|---|---|---|---|
| Pharmacology | subjects/pharma/PROFILE.md | subjects/pharma/TUTOR.md | subjects/pharma/reference/ | banks/text/pharmacology_pyq.md |
| Pathology | subjects/patho/PROFILE.md (draft) | subjects/patho/TUTOR.md | subjects/patho/reference/ | banks/text/pathology_pyq.md |
| Microbiology | subjects/micro/PROFILE.md (draft) | (to come) | (to come) | banks/text/microbiology_pyq.md |

Never mix subjects in one PDF. Use another subject's bank only for a one-line cross-link ("🔗 Patho asks this as HAEM-A3"). Codes repeat across subjects, so prefix another bank's ID ("Patho CVS-A3").

## 2. Where we are
One progress file per subject: progress/pharma.md, progress/patho.md, progress/micro.md. Each says what's done and what comes next. Update the subject's file after every delivered PDF.

## 3. Build a PDF
0. Read docs/DEPTH.md (depth bar and the four rules).
1. Start from the approved model for the question type (questions/pharma/unit1/GEN-A1, GEN-B1, GEN-C1 or GEN-D1.html): copy its page plan to questions/<subject>/unit<N>/<ID>.html and write the new question into it, keeping its number of charts and photos (questions/_TEMPLATE-explain-why.html is an older, thinner skeleton: don't start from it), following docs/FORMAT.md and the subject's PROFILE.md.
2. Photos: `python3 tools/photos.py find WORD` (library first), `article "Topic"`, `get KEY "File:..." WIDTH --tags .. --desc ..`. Check every new photo on a contact sheet (`sheet KEYS -o sheet.png`) before using it.
3. `python3 build.py questions/<subject>/unit1/A.html ... -o out/NAME.pdf --preview`. Exit code 2 = overflow or missing image (the page is named). Look at out/preview/*.png.

Needs: Python 3 + PyYAML; Node + Playwright with Chromium (or Python Playwright: build.py falls back to render.py); the Inter font if possible; network to commons.wikimedia.org, en.wikipedia.org and upload.wikimedia.org for new photos.

## 4. Rules that always apply
- **Depth over count (Anmol, Dec 2026):** no time or token limit. Read docs/DEPTH.md before writing any question: start from the approved model for the question type: GEN-A1 (long), GEN-B1 (explain why), GEN-C1 (mechanism) or GEN-D1 (short note), never from the last file written, and run `python3 tools/depth_check.py` on every file; below the bar means not written and not pushed. Turn on the push guard once per clone: `git config core.hooksPath .githooks`.
- Quote PYQs word for word with ID, ×N and years. Never invent a PYQ, year, count, page number, statistic, trial, approval, notification or brand. Items marked ADDED were never asked.
- Say "I'm not certain" when true. India facts carry ✓ searched / F file / ? not checked.
- Follow subjects/STYLE.md in every subject.
- Reference lines marked [memory] or [Oct file] are unchecked. Before such a number goes on a page, search it; then update that line in the reference file to [checked: source, date] and commit it.
- This repo is PUBLIC: never commit textbook PDFs, page scans or personal details.
