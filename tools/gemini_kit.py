#!/usr/bin/env python3
"""Make one text file per micro PDF that the student can upload to the Gemini app (docs/GEMINI.md).

  python3 tools/gemini_kit.py M2 M8 ... -o DIR      the named PDFs
  python3 tools/gemini_kit.py all -o DIR            every PDF that still has a set to write

Each file holds the brief (tools/gemini/BRIEF.md), the micro rules (subjects/micro/PROFILE.md), the tag table
(docs/FORMAT.md, "Disease sets"), the approved sample M1, the exact questions from the bank, and the steps to ask for.
A set whose file already exists in questions/micro/M<n>/ is left out.
"""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from build import load_bank  # noqa: E402

SIZE = {"🔴": "must", "🟡": "less", "⚪": "exam"}
WORD = {"must": "🔴 must-know: 4 to 5 explanation pages", "less": "🟡 less common: 2 explanation pages", "exam": "⚪ exam-only: half a page of explanation"}
CLOSE = " Close the set: `<top3>`, the most common mistake (`warn`), 3 check-yourself questions with answers (`self`)."
BUDGET = 5.0  # pages in one step: more than this and a chat reply gets cut off
rd = lambda p: open(os.path.join(ROOT, p), encoding="utf-8").read()


def plan():
    """progress/micro.md table -> {"M2": [set, ...]}. A set: k, name, slug, size, ids, prefix, file, done."""
    out, used = {}, set()
    names = {re.sub(r"^sketch-", "", f).split("-")[0].split(".")[0] for f in os.listdir(os.path.join(ROOT, "snippets", "svg"))}  # prefixes other charts already use
    for pdf, cell in re.findall(r"^\| (M\d+) \| (.*?) \|", rd("progress/micro.md"), re.M):
        sets = []
        for k, line in enumerate(cell.split("<br>"), 1):
            m = re.match(r"(🔴|🟡|⚪) \*\*(.+?)\*\*: (.*)", line.strip())
            if not m: sys.exit(f"{pdf}: can't read this line of the PDF plan: {line[:60]}")
            ids = re.findall(r"[A-Z]+-[A-D]\d+", re.sub(r"\(.*?\)", "", m.group(3)))
            slug = re.sub(r"[^a-z0-9]+", "-", re.sub(r"\(.*?\)", "", m.group(2)).split(",")[0].split(":")[0].lower()).strip("-")
            have = glob.glob(os.path.join(ROOT, f"questions/micro/{pdf}/{k}-*.html"))
            pre = next(p for p in [slug.replace("-", "")[:n] for n in (4, 5, 6, 8, 12)] + [f"{pdf.lower()}s{k}"] if p not in used and (have or p not in names))
            used.add(pre)
            sets.append(dict(pdf=pdf, k=k, name=m.group(2), slug=slug, size=SIZE[m.group(1)], ids=ids, prefix=pre,
                             file=f"{k}-{slug}", done=bool(have), path=have[0] if have else ""))
        out[pdf] = sets
    return out


def steps(sets):
    """Cut the sets still to write into steps of about BUDGET pages. Each step: list of (set, part, what, ids)."""
    out, cur, room = [], [], BUDGET
    part = {}

    def put(s, what, ids, cost):
        nonlocal cur, room
        if cur and cost > room: out.append(cur); cur, room = [], BUDGET
        if cur and cur[-1][0] is s and what == "answers" and cur[-1][2] == what: cur[-1][3].extend(ids)
        else:
            part[s["file"]] = part.get(s["file"], 0) + 1
            cur.append([s, part[s["file"]], what, list(ids)])
        room -= cost
    for s in sets:
        if s["size"] == "exam": put(s, "all", s["ids"], .5 + sum(2 if "-A" in i else .4 for i in s["ids"])); continue
        put(s, "explanation", [], {"must": 5, "less": 2}[s["size"]])
        for i in sorted(s["ids"], key=lambda i: i.split("-")[1][0] != "A"): put(s, "answers", [i], 2 if "-A" in i else .4)
    if cur: out.append(cur)
    return out


def question(q):
    f = lambda x: x["text"] + "".join("\n    " + p for p in x["parts"])
    kind = {"A": "long question", "B": "short note", "C": "comment on", "D": "difference"}[q["group"]]
    if q["group"] == "D" and not re.search(r"differ|&| and | vs|versus|compare|between", q["text"], re.I):  # e.g. BSI-D1: a short note filed under D
        kind = "short note, though its ID has a D: write it as a short note, and still put one small table in it"
    t = f'- **{q["id"]}** ({kind}{", marks " + q["marks"] if q["marks"] else ""}): {f(q)}'
    for x in q["also"]: t += f'\n  - same question, other wording: **{x["id"]}**{" (marks " + x["marks"] + ")" if x["marks"] else ""}: {f(x)}'
    return t


def neutral(t):
    t = re.sub(r" \((?:decided with |approved by )?Anmol[^)]*\)", "", t)
    t = t.replace("Same look as questions/pharma/unit1/GEN-A1.html, pages 6-7: s", "S")
    t = re.sub(r" His pharma and patho PDFs take long to read; micro must be", " The notes must be", t)
    t = re.sub(r" Where this file differs from subjects/STYLE\.md.*", "", t)
    t = t.replace(" All 353 get a full answer.", "").replace(", same clean design as pharma and patho", "")
    return re.sub(r"\bAnmol\b", "the student", t)


def section(text, title):
    return re.search(rf"^## {re.escape(title)}.*?(?=^## |\Z)", text, re.M | re.S).group(0).strip()


def kit(pdf, sets, bank):
    prof, todo, done = rd("subjects/micro/PROFILE.md"), [s for s in sets if not s["done"]], [s for s in sets if s["done"]]
    rules = "\n\n".join(section(prof, t) for t in ("What Anmol wants from micro", "Shape", "Exam answers", "Lab diagnosis", "Focus weights", "In every PDF"))
    fmt = section(rd("docs/FORMAT.md"), "Disease sets"); tags = fmt[fmt.index("| Tag |"):fmt.index("Every other block")]
    ex = []
    for f in ("1-malaria", "2-culture-media"):
        body = re.sub(r"\A---.*?---\n", "", rd(f"questions/micro/M1/{f}.html"), flags=re.S)
        ex.append(f"## Example: {f}\n\n```\n{body.strip()}\n```")
    for d in ("mal-idea", "mal-relapse", "cm-family", "sketch-mal-slide", "sketch-cm-lj"):
        ex.append(f"## Example drawing\n\n```\n<drawing name=\"{d}\">\n{rd(f'snippets/svg/{d}.svg').strip()}\n</drawing>\n```")
    qs = [f'## Set {s["k"]}: {s["name"]} ({WORD[s["size"]]})\n\n' + "\n".join(question(bank[i]) for i in s["ids"]) for s in todo]
    old = "".join(open(s["path"], encoding="utf-8").read() for s in done)
    cols = max(1, 3 - len(re.findall(r'<div class="col">', "".join(re.findall(r"<lastlook>.*?</lastlook>", old, re.S)))))
    todo_steps, lines = steps(todo), []
    for n, st in enumerate(todo_steps, 1):
        lines.append(f"## Step {n}")
        for s, p, what, ids in st:
            mark = f'`@@FILE {s["file"]} PART {p}@@`'
            spot = "" if n > 1 or s is not todo[0] or "<spot>" in old else " Begin with one `<spot>` for the whole PDF: one clue table that covers every set."
            if what == "explanation":
                lines.append(f'- {mark}: the explanation pages of **{s["name"]}** ({WORD[s["size"]]}).{spot} Drawing prefix `{s["prefix"]}`.')
            else:
                last = CLOSE if ids[-1] == sorted(s["ids"], key=lambda i: "-A" not in i)[-1] else ""
                if what == "all": lines.append(f'- {mark}: the whole of **{s["name"]}** ({WORD[s["size"]]}): the idea on the first page with the first answers beside it (as in example 2-culture-media), then the rest of {", ".join(ids)}.{spot}{CLOSE} Drawing prefix `{s["prefix"]}`.'); continue
                lines.append(f'- {mark}: the exam answers {", ".join(ids)} of **{s["name"]}**.{last} Drawing prefix `{s["prefix"]}`.')
        if n == len(todo_steps):
            lines.append(f'- At the end of the last file, add `<lastlook>` for {"these sets" if done else "the whole PDF"}: {cols} column{"s" if cols > 1 else ""} (`<div class="col">`), with the top points, the answer blocks and the sketches to remember.')
    return (rd("tools/gemini/BRIEF.md").strip() + "\n\n# Rules for microbiology\n\n" + neutral(rules).replace("\n## ", "\n### ").replace("## ", "### ", 1)
            + "\n\n# Tags\n\n" + tags.strip() + "\n\nThe examples below show every other class you may use (`rule`, `warn`, `box`, `alike`, `india`, `note`, `self`, `ph2`, `ladder`, `skeleton`, `top3`).\n\n"
            + "# Finished examples: copy their structure, length and level\n\n" + "\n\n".join(ex)
            + f"\n\n# The questions of this batch ({pdf})\n\n" + "\n\n".join(qs) + "\n\n# Steps\n\n" + "\n".join(lines) + "\n"), len(todo_steps)


def main(a):
    out = a[a.index("-o") + 1] if "-o" in a else "out/gemini"
    want = [x for x in a if re.fullmatch(r"M\d+|all", x)]
    if not want: sys.exit(__doc__)
    os.makedirs(out, exist_ok=True)
    bank, p, total = load_bank("micro"), plan(), 0
    for pdf in p if "all" in want else want:
        if all(s["done"] for s in p[pdf]): print(pdf, "already written"); continue
        text, n = kit(pdf, p[pdf], bank); total += n
        open(os.path.join(out, f"Gemini-{pdf}.txt"), "w", encoding="utf-8").write(text)
        print(f'{pdf}: {n} steps, {sum(len(s["ids"]) for s in p[pdf] if not s["done"])} questions, {len(text) // 1024} KB, sets {", ".join(s["file"] for s in p[pdf] if not s["done"])}')
    print("steps in all:", total)


if __name__ == "__main__":
    main(sys.argv[1:])
