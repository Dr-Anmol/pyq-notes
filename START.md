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
| **Build**: collect the photos, make the PDF, check every page, send it | any Claude chat that can run code and reach the photo sites (section 3, "Needs"); no project needed | "pharma: build the next batch" |

- **Micro writing (23 Dec 2026):** done with the Gemini app, then brought in with tools/gemini_import.py. Steps: docs/GEMINI.md.
- "Next batch" = the first row in that subject's progress file with the right status: `to write` or `REDO` for writing, `READY TO BUILD` or `REBUILD` for building. If Anmol names a subject only, tell him the batch you are taking by its name and topics.
- **Several chats can work at once, one batch each (Anmol, 23 Dec 2026).** Every chat follows these rules, inside his project or outside it (Claude Duet):
  1. **Claim the batch first.** Pull, set its row to `IN PROGRESS (write or build, date, time)`, e.g. `IN PROGRESS (write, 23 Dec 2026, 17:49 IST)` (Indian time: `TZ=Asia/Kolkata date "+%d %b %Y, %H:%M IST"`), and push that one line. Start only after the push has gone through. If it is refused, another chat pushed first: `git fetch origin main && git reset --keep origin/main` (removes only your claim), read the row again, and claim it again only if it is still free.
  2. **An IN PROGRESS row belongs to another chat: take the next one.** Take it over only if Anmol says so, or if it was left behind: the time on the row is more than 24 hours old (a working chat renews it at every save), or, on a row with a date and no time, the whole next day has passed. Then put your own time on it, keep the questions already saved, write only the missing ones, and tell Anmol.
  3. **Save every finished question to main straight away**, not the whole batch at the end, so a stop at the usage limit loses one question at most. Check it first (section 4), and put the new time on your row in the same push. In a build, save the photos and fixes you have looked at in the same way. The row stays IN PROGRESS until the whole batch is done.
  4. **Pull before every push, and never force-push.** In this order: commit your question files; `git pull --no-rebase --no-edit origin main`; only then edit the progress file (edited before the pull, it clashes with the chat on the next row); commit; `git push origin HEAD:main`. If the push is refused, pull and push again. If a pull reports a conflict, keep both chats' work. Change only your own batch: its question files, charts and photos, its row, and at the end the subject's "Now" lines, counted again after the pull. **Photos:** pull once before a photo run, so you have the newest `tools/photos.py` (since 23 Dec 2026 it adds only its own lines to library/photos.yaml), and don't pull while it is running. If git refuses a pull because of that file, commit it and pull again: never undo it or copy an older one over it.
  5. **After a pause, pull before anything else.** If your row still has the time you wrote, carry on from the first question that isn't saved. If it has another time or status, another chat took it over: stop and tell Anmol.
  6. **Same quality in every chat, however many are running:** this file, the subject's files, the approved model and the depth check, for every question.
- When finished, set the status (`READY TO BUILD`, or `BUILT date, PDF name, pages`) and push. This file, the profiles and the progress files are the only record: if a chat's memory says something else, the repo is right.
- **Pushing:** a chat can always download the repo. To push, it needs GitHub access to Dr-Anmol/pyq-notes with write permission (in Claude: add the repository with push access). If it can't push, give Anmol the PDF plus the changed files, and say so.
- **Merging a checked build (Anmol, 22 Dec 2026):** once a build is checked (the batch passes depth_check, the PDF builds with no overflow or missing image, and every page has been looked at), the chat that built it merges its own work into main itself: push to main, or open a pull request and merge it. Don't ask Anmol to approve or merge it. This covers checked work only (the batch's files, photos, charts and its progress line), including what is saved along the way (rule 3 above). Push as in rule 4 above.
- **Short asks do the whole job (Anmol, 23 Dec 2026).** Anmol won't paste a long prompt. A short ask in his own words, in any language, such as "pharma build", "patho write", "micro build next batch" or "fix the photos in GEN-A3", means the whole job from start to finish, with no further prompt: pull the latest main, read this file and the subject's files, take the next batch (or the one he named), claim it, do the work, check it, save each finished question to main as you go (or open a pull request and merge it), and update the progress file. Writing and other repo work go to main the same way as a checked build. Stop to ask only when a choice is truly his.
- **Closing report, every time.** End with these three lines in simple words, plus the PDF for a build and anything that didn't work (such as photos not found):
  1. **Pushed to main:** yes or no. If no, why, what Anmol must do, and the changed files attached.
  2. **Batch marked:** `BUILT (date, PDF, pages)` for a build, `READY TO BUILD` for writing, or the status it was left in and why.
  3. **Next:** the next batch for that subject by name and topics, and the short words to say for it (for example "pharma build").

## 1. Read the shared style, then the subject's folder
subjects/STYLE.md applies to ALL subjects (simple explanations, average-student answers, ★ top 3, detail over time).

| Subject | Profile (PDF recipe) | Teaching instructions | Reference files | Bank |
|---|---|---|---|---|
| Pharmacology | subjects/pharma/PROFILE.md | subjects/pharma/TUTOR.md | subjects/pharma/reference/ | banks/text/pharmacology_pyq.md |
| Pathology | subjects/patho/PROFILE.md | subjects/patho/TUTOR.md | subjects/patho/reference/ | banks/text/pathology_pyq.md |
| Microbiology | subjects/micro/PROFILE.md (short, by disease: overrides the shared page and depth rules; file format: docs/FORMAT.md, "Disease sets"; approved model: questions/micro/M1/, 23 Dec 2026; the rest is on hold until Anmol asks) | (to come) | (to come) | banks/text/microbiology_pyq.md |

Never mix subjects in one PDF. Use another subject's bank only for a one-line cross-link ("🔗 Patho asks this as HAEM-A3"). Codes repeat across subjects, so prefix another bank's ID ("Patho CVS-A3").

## 2. Where we are
One progress file per subject: progress/pharma.md, progress/patho.md, progress/micro.md. Each says what's done and what comes next. Update the subject's file after every delivered PDF.

## 3. Build a PDF
0. Read docs/DEPTH.md (depth bar and the four rules).
1. **Pathology:** start from the patho models listed in subjects/patho/PROFILE.md. **Microbiology:** start from the approved sample questions/micro/M1/ and docs/FORMAT.md, "Disease sets" (one file per disease, not per question). **Pharmacology:** start from the approved model for the question type (questions/pharma/unit1/GEN-A1, GEN-B1, GEN-C1 or GEN-D1.html): copy its page plan to questions/<subject>/unit<N>/<ID>.html and write the new question into it, keeping its number of charts and photos (questions/_TEMPLATE-explain-why.html is an older, thinner skeleton: don't start from it), following docs/FORMAT.md and the subject's PROFILE.md.
2. Photos come FIRST (see "Photos are never dropped for speed" in section 4): `python3 tools/photos.py needs FILES` lists every photo still to find. Look in this order, and go on to the next source for whatever is still missing:
   1. `find WORD`: the library.
   2. `papers "raynaud fingers" -o cand.png`: open-access medical papers, in seconds. Best for patients, signs, specimens, scans, ECGs, smears.
   3. `nature "Datura stramonium" -o cand.png`: plants, animals, fungi, in seconds.
   4. **Wikimedia, always, for the rest:** `article "Topic" "Topic"`, `category "Topic"`, `search "words"`. Best for drug strips, ampoules, devices, everyday things. Slow, so ask for many topics in one command.

   Then one `batch FILE.tsv` for all of them (any mix of sources), or `get KEY ID WIDTH --tags .. --desc .. [--crop L,T,R,B]`. Look at every new photo on a contact sheet (`sheet KEYS -o sheet.png`) before using it. `python3 tools/photos.py` with no words prints the full help.
3. `python3 build.py questions/<subject>/unit1/A.html ... -o out/NAME.pdf --preview`. Exit code 2 = overflow, missing image, or a PHOTO NEEDED note nobody filled (it is named). Look at out/preview/*.png.

Needs: Python 3 + PyYAML; Node + Playwright with Chromium (or Python Playwright: build.py falls back to render.py); the Inter font if possible; for new photos, network to commons.wikimedia.org, en.wikipedia.org, upload.wikimedia.org (Wikimedia), www.ebi.ac.uk, pmc-oa-opendata.s3.amazonaws.com (papers), api.inaturalist.org and inaturalist-open-data.s3.amazonaws.com (nature). If only Wikimedia can be reached, use Wikimedia for everything and tell Anmol the others are blocked in that chat.

## 4. Rules that always apply
- **Depth over count (Anmol, Dec 2026):** no time or token limit. Read docs/DEPTH.md before writing any question: start from the approved model for the question type (patho: subjects/patho/PROFILE.md; others: GEN-A1 long, GEN-B1 explain why, GEN-C1 mechanism, GEN-D1 short note), never from the last file written, and run `python3 tools/depth_check.py` on every file (it also checks the viva, look-alikes, night-before and "Since" blocks); below the bar means not written and not pushed. Then check the fit with `build.py --placeholders`. Turn on the push guard once per clone: `git config core.hooksPath .githooks`.
- **Photos are never dropped for speed (Anmol, 22 Dec 2026).** Each PDF is the only one Anmol studies for that question (its night-before page is his last look before the exam), so it must be complete when he gets it. There is no second version to fix gaps in.
  1. **Photos first.** A chat that can reach the photo sites collects the photos before writing. A writer that can't (Claude Duet) writes PHOTO NEEDED notes marked must or nice (docs/FORMAT.md), and the builder collects them before building. List every photo the PDF needs and mark each one *must-have* (he has to recognise it: a lesion, a sign, a slide, a specimen) or *nice-to-have* (background, e.g. gutka packets). Fetch them all as one batch.
  2. **Every photo gets done; the fast sites are extra, not a replacement (Anmol, 23 Dec 2026).** Papers and nature come first because they answer in seconds; whatever they don't have is found on Wikimedia, as before. Wikimedia makes us wait, often a minute or more per photo: give each command about 10 minutes and run the same command again if it stops (it skips what it already has). "NOT CHECKED" means the site did not answer. Only say "no free photo exists" after `papers` (tried with two or three wordings), `article`, `category` and `search` have all really answered.
  3. **A must-have photo is never missing silently.** Work down this list until one step fills the gap: (a) another photo of the same thing, with an honest caption (e.g. dry gangrene of the toes from another cause, labelled as that); (b) other free medical photo sites (e.g. CDC PHIL, Wellcome Collection), checking the licence and writing the credit into library/photos.yaml; (c) a clear drawing, labelled as a drawing; (d) exact search words printed in that spot. Tell him about every replacement when you send the PDF.
  4. **A nice-to-have photo** is left out only after every source has really answered with nothing suitable. Then delete its note, and name it when you send the PDF.
  5. **Late finds** go into library/photo-wishlist.tsv and the library, for the next question on a related topic. Never ask him to download an old PDF again.
  6. Never lower the photo count, or swap a photo for a chart, because the site is slow. Look at every photo before using it: file names and captions are sometimes wrong, and `papers` also returns charts. Prefer photos where the patient can't be recognised.
- Quote PYQs word for word with ID, ×N and years. Never invent a PYQ, year, count, page number, statistic, trial, approval, notification or brand. Items marked ADDED were never asked.
- Say "I'm not certain" when true. India facts carry ✓ searched / F file / ? not checked.
- Follow subjects/STYLE.md in every subject.
- Reference lines marked [memory] or [Oct file] are unchecked. Before such a number goes on a page, search it; then update that line in the reference file to [checked: source, date] and commit it.
- This repo is PUBLIC: never commit textbook PDFs, page scans or personal details.
