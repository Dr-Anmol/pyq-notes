# pyq-notes

Landscape study PDFs for WBUHS 2nd-year MBBS PYQs (pharmacology and pathology now; microbiology next):
full explanation → exam answer → lock-it-in, with real, freely licensed photos and simple charts.

```
START.md                      read first: how any Claude uses this repo, per subject
subjects/<subject>/           PROFILE.md (PDF recipe), TUTOR.md (teaching instructions), reference/ files
progress/<subject>.md         what's done and what's next
banks/text/*_pyq.md          PYQ banks: pharmacology, pathology, microbiology (exact wording, counts, years) → banks/README-banks.md
questions/<subject>/unit<N>/<ID>.html   one file per question (front matter + <page> blocks)  → docs/FORMAT.md
questions/_TEMPLATE-*.html    blank skeletons to copy
template/style.css            the fixed design language
snippets/svg/*.svg            reusable charts (<chart name="..."/>)
library/photos/ + photos.yaml photo library with credits (<photo key="...">)
tools/photos.py               find / download / credit / contact-sheet photos
build.py + render.js/.py      question files → PDF, overflow check, page previews
```

## Build

```
python3 build.py questions/pharma/unit1/GEN-B1.html -o out/example.pdf --preview
python3 build.py questions/pharma/unit1/GEN-D2.html -o /tmp/test.pdf --placeholders   # layout check before the photos exist
```
Needs Python 3 with PyYAML, Node with Playwright + Chromium, and the Inter font. Exit code 2 = a page overflows or an image is missing (the message names the page).

## Photos

```
python3 tools/photos.py find steroid                       # already in the library?
python3 tools/photos.py needs questions/pharma/unit1/ANS-A*.html   # photos these files still need
python3 tools/photos.py papers "raynaud fingers" -o cand.png       # open-access medical papers (fast): patients, specimens, scans
python3 tools/photos.py nature "Datura stramonium" -o cand.png     # iNaturalist (fast): plants, animals, fungi
python3 tools/photos.py article "Digoxin" "Phenytoin"      # Wikimedia: images used in Wikipedia articles (drugs, devices)
python3 tools/photos.py get dig_ecg "File:DigToxCrop.jpg" 1000 --tags digoxin,ecg --desc "ECG in digoxin toxicity"
python3 tools/photos.py get ice_pack_test "PMC11645178/cureus-0016-00000073581-i01.jpg" 700 --tags myasthenia --desc "Ice-pack test"
python3 tools/photos.py sheet dig_ecg lithium -o /tmp/sheet.png   # look before using
```
Network hosts: START.md, section 3. Wikimedia rate-limits; the script waits and retries.
Credits: each image keeps its author, source and licence in `library/photos.yaml`, printed under it in the PDF.

Finished PDFs are not committed (`out/` is ignored); they are delivered to the Claude project's files.
