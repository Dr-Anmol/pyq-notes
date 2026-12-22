#!/usr/bin/env python3
"""Depth check for question files (see docs/DEPTH.md).

  python3 tools/depth_check.py FILE.html ...        PASS/FAIL per file, exit 1 if any FAIL
  python3 tools/depth_check.py --report FILE ...    the same, as a table against the reference file
  python3 tools/depth_check.py --all                every question file in questions/

A file below the bar for its group must not be marked written or pushed.
"""
import re, sys, glob, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Bars measured from Anmol-approved references (docs/DEPTH.md). About 90% of the reference.
# B, C and D share one bar (all 5-6 marks, same page plan): about 90% of the leanest of the three
# models Anmol approved on 20 Dec 2026 (GEN-B1, GEN-C1, GEN-D1, "this is the level that I want").
# viva, look-alikes, the night: line and "Since KDT8/Robbins" in every group: added 22 Dec 2026 (Anmol: "add all these changes").
# pages = at least this many teaching + exam pages (the night page is added by build.py);
# bare = most pages allowed with no <chart> and no <sketch> (None = not checked).
BARS = {
    'A': dict(ref='questions/pharma/unit1/GEN-A1.html', words=1700, penwords=260, charts=3, photos=5,
              tables=3, rungs=5, breaks=1, since=1, viva=3, alike=1, night=1, pages=0, bare=None),
    'B': dict(ref='questions/pharma/unit1/GEN-B1.html', words=880, penwords=120, charts=5, photos=6,
              tables=1, rungs=5, breaks=1, since=1, viva=3, alike=1, night=1, pages=5, bare=0),
    'C': dict(ref='questions/pharma/unit1/GEN-C1.html', words=880, penwords=120, charts=5, photos=6,
              tables=1, rungs=5, breaks=1, since=1, viva=3, alike=1, night=1, pages=5, bare=0),
    'D': dict(ref='questions/pharma/unit1/GEN-D1.html', words=880, penwords=120, charts=5, photos=6,
              tables=1, rungs=5, breaks=1, since=1, viva=3, alike=1, night=1, pages=5, bare=0),
}
KEYS = ['words', 'penwords', 'charts', 'photos', 'tables', 'rungs', 'breaks', 'since', 'viva', 'alike', 'night', 'pages']
NAMES = dict(words='words', penwords='exam-answer words', charts='charts', photos='photo slots',
             tables='tables', rungs='why-ladder rungs', breaks='"where the analogy breaks"', since='"Since KDT8/Robbins" line',
             viva='viva questions', alike='look-alikes box', night='night: line in the front matter',
             pages='pages', bare='pages with no chart')

def measure(path):
    s = open(path, encoding='utf-8').read()
    fm = re.search(r'^---\n(.*?)\n---\n', s, re.S)
    body = s[fm.end():] if fm else s
    g = re.search(r'^group: (\w)', s, re.M)
    txt = re.sub(r'<!--.*?-->', ' ', body, flags=re.S)
    txt = re.sub(r'<[^>]+>', ' ', txt)
    pages = re.split(r'<page\b', body)[1:]
    pen = ' '.join(re.findall(r'<div class="pen">(.*?)</div>\s*</div>', body, re.S))
    return dict(group=g.group(1) if g else '?',
                words=len(txt.split()),
                penwords=len(re.sub(r'<[^>]+>', ' ', pen).split()),
                charts=body.count('<chart '),
                photos=body.count('<photo ') + body.count('PHOTO NEEDED'),
                tables=body.count('<table'),
                rungs=body.count('<rung '),
                breaks=int('Where the analogy breaks' in body or 'where the analogy breaks' in body),
                since=int('Since KDT8' in body or 'Since Robbins' in body),
                viva=len(re.findall('<li>', (re.search(r'<div class="viva">.*?</ol></div>', body, re.S) or [''])[0])),
                alike=int('class="alike"' in body or 'ook-alike' in body),
                night=int(bool(fm and re.search(r'^night: \S', fm.group(1), re.M))),
                pages=len(pages),
                bare=sum(1 for p in pages if '<chart ' not in p and '<sketch ' not in p))

def check(path):
    m = measure(path); bar = BARS.get(m['group'])
    if not bar: return m, None, []
    short = [k for k in KEYS if m[k] < bar[k]]
    if bar.get('bare') is not None and m['bare'] > bar['bare']:
        short.append('bare')
    return m, bar, short

def main(argv):
    report = '--report' in argv
    files = [a for a in argv if not a.startswith('--')]
    if '--all' in argv:
        files = sorted(glob.glob(os.path.join(ROOT, 'questions/*/unit*/*.html')))
    bad = 0
    for f in files:
        m, bar, short = check(f)
        name = os.path.basename(f)[:-5]
        if bar is None:
            print(f'{name}: no bar for group {m["group"]}'); continue
        ok = not short; bad += (not ok)
        if report:
            ref = measure(os.path.join(ROOT, bar['ref']))
            rname = os.path.basename(bar['ref'])[:-5]
            print(f'{name} [{m["group"]}] {"PASS" if ok else "FAIL"}')
            for k in KEYS:
                flag = '' if m[k] >= bar[k] else '   <-- below bar'
                print(f'   {NAMES[k]:28s} {m[k]:5d}   bar {bar[k]:5d}   {rname} {ref[k]:5d}{flag}')
            if bar.get('bare') is not None:
                flag = '' if m['bare'] <= bar['bare'] else '   <-- above limit'
                print(f'   {NAMES["bare"]:28s} {m["bare"]:5d}   max {bar["bare"]:5d}   {rname} {ref["bare"]:5d}{flag}')
        else:
            print(f'{name}: {"PASS" if ok else "FAIL"}' + ('' if ok else '  below bar: ' + ', '.join(
                f'{NAMES[k]} {m[k]}>{bar[k]}' if k == 'bare' else f'{NAMES[k]} {m[k]}<{bar[k]}' for k in short)))
    return 1 if bad else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
