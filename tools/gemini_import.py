#!/usr/bin/env python3
"""Turn Gemini's replies (pasted text, one or more files) into micro disease-set files (docs/GEMINI.md).

  python3 tools/gemini_import.py M2 REPLY.txt [REPLY2.txt ...] [--check]     --check: report only, write nothing

Reads the @@FILE ... PART n@@ blocks, joins the parts of each set, writes questions/micro/M<n>/<k>-<name>.html and
the drawings to snippets/svg/. The front matter comes from the PDF plan, so Gemini can't change an ID.
Nothing that already exists is overwritten unless --force is given. Exit code 2 = something is missing or marked [CHECK].
A clean report means the FORMAT is right. It says nothing about the medical facts: those are read by a person.
"""
import os, re, sys
import xml.dom.minidom

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
from gemini_kit import plan, load_bank  # noqa: E402

SVG = os.path.join(ROOT, "snippets", "svg")
BAD = re.compile(r"<\s*(script|iframe|object|embed|link|style|foreignObject|image|img|base|meta)\b|\son\w+\s*=|javascript:|file:|(?:xlink:)?href\s*=|url\((?!#)|@import", re.I)


def clean(t):
    t = t.replace("\r\n", "\n").replace("\u200b", "").replace("\ufeff", "").replace("\u00a0", " ")
    t = re.sub(r"^\s*```\w*\s*$", "", t, flags=re.M)
    # a notes app may curl the quotes: straighten them inside tags and photo notes only
    fix = lambda m: re.sub("[\u201c\u201d\u201f]", '"', m.group(0))
    return re.sub(r"<!--.*?-->|<[^<>]+>", fix, t, flags=re.S)


def main(a):
    if len(a) < 2: sys.exit(__doc__)
    pdf, files = a[0], [x for x in a[1:] if not x.startswith("--")]
    sets, bank, bad, note = {s["file"]: s for s in plan()[pdf]}, load_bank("micro"), [], []
    text = clean("\n".join(open(f, encoding="utf-8").read() for f in files))
    parts, cut = {}, set()
    for name, n, body, end in re.findall(r"@@FILE ([\w-]+) PART (\d+)@@(.*?)(@@END@@|(?=@@FILE )|\Z)", text, re.S):
        at = (name, int(n))
        if name not in sets: bad.append(f"unknown file name {name}"); continue
        if at in cut: body = parts[at] + body; note.append(f"{name} part {n}: a cut-off reply was joined to its continuation, look at the join")
        elif at in parts: note.append(f"{name} part {n} came twice: the later one is used")
        parts[at] = body
        cut.discard(at) if end else cut.add(at)
    for name, n in sorted(cut): bad.append(f"{name} part {n} has no @@END@@ (the reply was probably cut off)")
    if not parts: sys.exit("no @@FILE ... PART n@@ block found")
    for name in sorted({n for n, _ in parts}):
        s = sets[name]; nums = sorted(p for n, p in parts if n == name)
        if nums != list(range(1, len(nums) + 1)): bad.append(f"{name}: has parts {nums}, one is missing")
        body = "\n".join(parts[name, p] for p in nums)
        draws = dict(re.findall(r'<drawing name="([^"]+)">\s*(.*?)\s*</drawing>', body, re.S))
        body = re.sub(r'<drawing name="[^"]+">.*?</drawing>', "", body, flags=re.S).strip()
        body = re.sub(r"\A---.*?\n---\n", "", body, flags=re.S)
        for m in BAD.finditer(body + "".join(draws.values())): bad.append(f"{name}: not allowed: {m.group(0).strip()[:40]}")
        used = set(re.findall(r'<(?:chart|sketch)\s+name="([^"]+)"', body))
        for d in sorted(used - set(draws)):
            if not os.path.exists(os.path.join(SVG, d + ".svg")): bad.append(f"{name}: drawing {d} is used but was not sent")
        for d in sorted(set(draws) - used): note.append(f"{name}: drawing {d} was sent but is not used")
        for d, svg in draws.items():
            if not re.fullmatch(rf"(sketch-)?{s['prefix']}-[\w-]+", d): bad.append(f"{name}: drawing name {d} does not start with {s['prefix']}-")
            if "viewBox" not in svg: bad.append(f"{d}: no viewBox")
            try: xml.dom.minidom.parseString(svg)
            except Exception as e: bad.append(f"{d}: broken SVG ({e})")
            small = [float(x) for x in re.findall(r'font-size="([\d.]+)', svg) if float(x) < 9.4]
            if small: note.append(f"{d}: text as small as {min(small)}")
            for i in re.findall(r'\bid="([^"]+)"', svg):
                if not i.startswith(d): bad.append(f"{d}: id {i} should start with {d}")
        seen = set(re.findall(r'<(?:ask|askhead|reworded)\b[^>]*\bid="([^"]+)"', body))
        want = [i for lead in s["ids"] for i in [lead] + [x["id"] for x in bank[lead]["also"] if "-A" in lead]]
        for i in want:
            if i not in seen: bad.append(f"{name}: no answer for {i}")
        for i in sorted(seen - set(want)): bad.append(f"{name}: {i} does not belong to this set")
        if body.count("<page") != body.count("</page>"): bad.append(f"{name}: <page> tags don't match (cut off?)")
        for m in re.finditer(r".{0,70}\[CHECK\]", re.sub(r"<[^>]+>", "", body)): bad.append(f"{name}: to check: {m.group(0).strip()}")
        head = f'---\nset: {s["name"]}\nsubject: micro\npdf: {pdf}\nsize: {s["size"]}\nids: {" ".join(s["ids"])}\n---\n\n'
        path = os.path.join(ROOT, "questions", "micro", pdf, name + ".html")
        clash = [p for p in [path] + [os.path.join(SVG, d + ".svg") for d in draws] if os.path.exists(p)]
        print(f'{name}: {body.count("<page")} pages, {len(seen)} questions, {len(draws)} drawings, {body.count("PHOTO NEEDED")} photos to find')
        if clash and "--force" not in a: bad.append(f"{name}: already exists, not overwritten: {', '.join(os.path.relpath(c, ROOT) for c in clash[:4])}"); continue
        if "--check" in a or any("not allowed" in b for b in bad): continue
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "w", encoding="utf-8").write(head + body + "\n")
        for d, svg in draws.items(): open(os.path.join(SVG, d + ".svg"), "w", encoding="utf-8").write(svg + "\n")
    if note: print("Notes:\n  " + "\n  ".join(note))
    if bad: print("TO FIX:\n  " + "\n  ".join(bad))
    sys.exit(2 if bad else 0)


if __name__ == "__main__":
    main(sys.argv[1:])
