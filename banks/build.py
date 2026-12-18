"""Build a PYQ study PDF on the Casebook design kit.

usage: python3 build.py <subject> <block or chapter> [--png] [--out file.pdf] [--work dir] [--kit dir] [--no-qa]
  e.g. python3 build.py pathology general --png
       python3 build.py pathology haematology
Subjects are folders of this repo (pathology, pharmacology, microbiology). Each keeps its own
questions.json, merges.json, blocks.json and topics/<block>.json; subjects never share files.

The design (fonts, tokens.css, bundle.css/js, render.py, qa.py) comes from the separate repo
Dr-Anmol/make-pdf-kit. It is found by --kit, then $MAKE_PDF_KIT, then a make-pdf-kit folder next to
this repo, then /home/claude/make-pdf-kit.
"""
import asyncio, json, os, re, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE]
import boards as P


def find_kit():
    opt = sys.argv[sys.argv.index('--kit') + 1] if '--kit' in sys.argv else None
    for k in [opt, os.environ.get('MAKE_PDF_KIT'), os.path.join(os.path.dirname(HERE), 'make-pdf-kit'), '/home/claude/make-pdf-kit']:
        if k and os.path.exists(os.path.join(k, 'render.py')) and os.path.exists(os.path.join(k, 'bundle.css')):
            return os.path.abspath(k)
    print('ERROR: design kit not found. Clone it next to this repo: git clone --depth 1 https://github.com/Dr-Anmol/make-pdf-kit /home/claude/make-pdf-kit')
    sys.exit(2)


KIT = find_kit()


def die(msg):
    print('ERROR:', msg); sys.exit(2)


def norm(s): return re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip()


def resolve(subject, ask):
    sdir = os.path.join(HERE, norm(subject).replace(' ', ''))
    subs = sorted(d for d in os.listdir(HERE) if os.path.isdir(os.path.join(HERE, d)) and d[0] not in '._')
    if not os.path.isdir(sdir): die('no subject "%s". Subjects: %s' % (subject, ', '.join(subs)))
    if not os.path.exists(os.path.join(sdir, 'questions.json')): die('%s has no questions.json yet: add that subject\'s PYQ PDF first (see README.md, "Adding a subject").' % os.path.basename(sdir))
    blocks = json.load(open(os.path.join(sdir, 'blocks.json')))

    def one(name):
        a = norm(name)
        for b in blocks['blocks']:
            if a in [norm(b['key']), norm(b['title'])] + [norm(x) for x in b['aliases']]:
                return b['key'], list(b['chapters'])
        for code, al in blocks['chapters'].items():
            if a in [norm(code)] + [norm(x) for x in al]:
                return code.lower(), [code]
        die('"%s" is not a block or chapter of %s. Blocks: %s. Chapters: %s' % (name, os.path.basename(sdir), ', '.join(b['key'] for b in blocks['blocks']), ', '.join(blocks['chapters'])))

    parts = [p for p in re.split(r'\s*(?:\+|,|&|\band\b)\s*', ask.strip(), flags=re.I) if p.strip()]
    if len(parts) == 1:
        key, codes = one(parts[0])
        return sdir, blocks, key, codes
    codes = []
    for p in parts:
        for c in one(p)[1]:
            if c not in codes: codes.append(c)
    order = list(blocks['chapters'])
    codes.sort(key=order.index)
    for b in blocks['blocks']:
        if b['chapters'] == codes: return sdir, blocks, b['key'], codes
    return sdir, blocks, '-'.join(c.lower() for c in codes), codes


HEAD = ('<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="file://{k}/tokens.css"><link rel="stylesheet" href="file://{k}/bundle.css">'
        '<link rel="stylesheet" href="file://{h}/pyq.css"></head><body style="margin:0;background:#fff">').format(k=KIT, h=HERE)


async def body_heights(foots):
    """body height of a board with each given footer (a long legend can wrap to two lines and push the body up)"""
    from playwright.async_api import async_playwright
    parts = [P.board('PROBE', 'night', 'Probe title', 'aside', '<div style="grid-column:1/-1"></div>', f) for f in foots]
    path = os.path.join(WORK, '_measure_foot.html'); open(path, 'w').write(HEAD + '\n'.join(parts) + '</body></html>')
    async with async_playwright() as p:
        exe = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
        b = await p.chromium.launch(executable_path=exe, args=['--no-sandbox', '--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1440, 'height': 1080})
        await pg.goto('file://' + path); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
        res = await pg.evaluate('''() => [...document.querySelectorAll('.cb-board-body')].map(b => b.getBoundingClientRect().height)''')
        await b.close()
    return res


async def measure(groups):
    """groups: {name: (width_px, [html, ...])} -> {name: [height, ...]}; also returns the board body size"""
    from playwright.async_api import async_playwright
    probe = P.board('PROBE', 'map', 'Probe title', 'aside', '<div id="probe-fill" style="grid-column:1/-1"></div>', P.legend([]))
    parts = [probe]
    for name, (w, items) in groups.items():
        parts.append('<div data-g="%s" style="width:%dpx">%s</div>' % (name, w, ''.join('<div class="m" style="width:%dpx;margin:0 0 30px">%s</div>' % (w, x) for x in items)))
    page_html = HEAD + '\n'.join(parts) + '</body></html>'
    path = os.path.join(WORK, '_measure.html'); open(path, 'w').write(page_html)
    async with async_playwright() as p:
        exe = '/usr/bin/google-chrome' if os.path.exists('/usr/bin/google-chrome') else None
        b = await p.chromium.launch(executable_path=exe, args=['--no-sandbox', '--allow-file-access-from-files'])
        pg = await b.new_page(viewport={'width': 1440, 'height': 1080})
        await pg.goto('file://' + path); await pg.evaluate('document.fonts.ready'); await pg.wait_for_timeout(300)
        res = await pg.evaluate('''() => { const out = {}; document.querySelectorAll('[data-g]').forEach(g => { out[g.dataset.g] = [...g.querySelectorAll(':scope > .m')].map(m => m.firstElementChild.getBoundingClientRect().height); });
            const bd = document.querySelector('.cb-board-body').getBoundingClientRect(); out.__body = [bd.width, bd.height]; return out; }''')
        await b.close()
    return res


def paginate(heights, Hs, ncols, gap):
    """greedy fill: columns top to bottom, boards left to right. Hs = available height per board (last value repeats)."""
    out, cur, used, n = [], [[]], 0, 0
    H = lambda: Hs[min(n, len(Hs) - 1)]
    for i, h in enumerate(heights):
        if h > H() + 1: raise ValueError('a card is taller than a board (%dpx > %dpx): split it' % (h, H()))
        need = h if not cur[-1] else used + gap + h
        if cur[-1] and need > H():
            if len(cur) < ncols: cur.append([])
            else: out.append(cur); cur = [[]]; n += 1
            need = h
        cur[-1].append(i); used = need
    out.append(cur)
    return out


def fills(pages, heights, H, gap):
    return [max(sum(heights[i] for i in c) + gap * (len(c) - 1) for c in pg if c) / H for pg in pages]


def even_cols(pages, heights, ncols, gap):
    """inside each board, split its cards (in order) into columns so the tallest column is as short as possible"""
    out = []
    for pg in pages:
        flat = [i for c in pg for i in c]
        if ncols == 1 or len(flat) < 2: out.append([flat]); continue
        hh = lambda seq: sum(heights[i] for i in seq) + gap * max(0, len(seq) - 1)
        best = min(range(1, len(flat)), key=lambda k: (max(hh(flat[:k]), hh(flat[k:])), -k))
        out.append([flat[:best], flat[best:]])
    return out


def balanced(heights, H, ncols, gap, floor=0.6):
    """fewest boards (greedy at full height), then the cut that makes the emptiest board as full as possible"""
    try:
        base = len(paginate(heights, [H], ncols, gap))
    except ValueError as err:
        die(str(err))
    best, best_min = None, -1
    h = H
    while h >= H * floor:
        try:
            pg = paginate(heights, [h], ncols, gap)
        except ValueError:
            break
        if len(pg) == base:
            pg = even_cols(pg, heights, ncols, gap)
            m = min(fills(pg, heights, H, gap))
            if m > best_min + 1e-9: best, best_min = pg, m
        h -= 3
    return best


def main():
    global WORK
    args, skip = [], False
    for a in sys.argv[1:]:
        if skip: skip = False; continue
        if a in ('--out', '--work', '--kit', '--topics'): skip = True; continue
        if not a.startswith('--'): args.append(a)
    if len(args) < 2: die(__doc__)
    opt = lambda k, d=None: (sys.argv[sys.argv.index(k) + 1] if k in sys.argv else d)
    subject, ask = args[0], ' '.join(args[1:])
    sdir, blocks, key, codes = resolve(subject, ask)
    tfile = opt('--topics') or os.path.join(sdir, 'topics', key + '.json')
    if not os.path.exists(tfile):
        die('no curated file %s yet. Write it first (schema: README.md, example: pathology/topics/general.json), then build again.' % os.path.relpath(tfile, HERE))
    cur = json.load(open(tfile))
    data = json.load(open(os.path.join(sdir, 'questions.json'))); merges = json.load(open(os.path.join(sdir, 'merges.json')))
    P.set_groups(data)
    WORK = os.path.abspath(opt('--work', '/tmp/pyq_%s_%s' % (os.path.basename(sdir), key))); os.makedirs(WORK, exist_ok=True)
    out_pdf = os.path.abspath(opt('--out', os.path.join(WORK, '%s_PYQ_%s.pdf' % (data['title'], re.sub(r'[^A-Za-z0-9]+', '_', cur['title']).strip('_')))))
    bank = P.Bank(data, merges)
    P.STATE['meta'] = P.E(cur['meta'])
    ctx = P.make_ctx(bank, blocks, cur)
    groups = ctx['groups']
    layout = cur.get('layout') or ('groups' if len(codes) == 1 and ctx['stats']['n_total'] >= 60 else 'chapters')
    runs = P.chapter_runs(ctx) if layout == 'chapters' else []
    if layout == 'groups':
        P.STATE['tabs'] = [('map', 'MAP')] + [(L, 'GROUP ' + L) for L in groups] + [('analysis', 'ANALYSIS'), ('night', 'LAST NIGHT')]
    else:
        P.STATE['tabs'] = [('map', 'MAP')] + [(c, P.ch_label(bank, c)) for c in codes] + [('analysis', 'ANALYSIS'), ('night', 'LAST NIGHT' if len(codes) <= 6 else 'NIGHT')]
    print('layout:', layout, '· runs:', runs)

    # ---------- question sections: items (cards with any headings) measured, split if too tall, then paged
    GAP, CGAP = 20, 24
    W = 1336
    colw = lambda n: int((W - (n - 1) * CGAP) / n)
    if layout == 'groups':
        qsecs = [{'key': 'group_' + L, 'title': 'Group %s · %s' % (L, P.GROUP_NAME[L].lower()), 'L': L, 'items': P.group_items(ctx, L)} for L in groups]
    else:
        qsecs = [{'key': 'run%d' % i, 'title': P.run_title(bank, r), 'run': r, 'items': P.run_items(ctx, r)} for i, r in enumerate(runs)]
    for q in qsecs:
        for it in q['items']: it['html'] = P.item_html(ctx, it)
    meas = {q['key']: (colw(2), [it['html'] for it in q['items']]) for q in qsecs}
    rank = P.ranked_topics(ctx); ntop, nnext = cur['top']['n'], cur['top']['next']
    top_keys, next_keys = rank[:ntop], rank[ntop:ntop + nnext]
    ctx['top_rank'] = {k: n for n, k in enumerate(rank, 1)}
    ctx['next_keys'] = next_keys
    meas['top'] = (colw(2), [P.top_card(ctx, n, k) for n, k in enumerate(top_keys, 1)])
    meas['nextc'] = (colw(2), [P.next_html(ctx, next_keys)])
    meas['tipA'] = (colw(2), [P.tip_html(ctx, 'A') or '<div></div>', P.timeline_html(ctx, 'A') or '<div></div>'])
    meas['fams'] = (W, [P.fam_html(ctx, f) for f in cur.get('families', [])])
    res = asyncio.run(measure(meas))
    bw, bh = res['__body']; H = bh - 6
    print('board body %dx%d' % (bw, bh))
    for q in qsecs:
        for it, h in zip(q['items'], res[q['key']]): it['h'] = h
    # a card taller than a column: keep the question with as many versions as fit, move the rest to continuation cards
    LIM = H - 10
    tall = [(q, it) for q in qsecs for it in q['items'] if it['h'] > LIM]
    if tall:
        var = {}
        for n, (q, it) in enumerate(tall):
            v = it['e'].ids[1:]; m = len(v)
            var['main%d' % n] = (colw(2), [P.item_html(ctx, it, vers=v[:k], more=k < m) for k in range(m + 1)])
            pairs = [(a, b) for a in range(m) for b in range(a + 1, m + 1)]
            var['cont%d' % n] = (colw(2), [P.item_html(ctx, it, vers=v[a:b], cont=True, more=b < m) for a, b in pairs] or ['<div></div>'])
            it['_pairs'] = pairs
        r2 = asyncio.run(measure(var))
        for n, (q, it) in enumerate(tall):
            v = it['e'].ids[1:]; m = len(v)
            mains = r2['main%d' % n]; conts = dict(zip(it['_pairs'], r2['cont%d' % n]))
            fit = [k for k in range(m + 1) if mains[k] <= LIM]
            if not fit: die('%s is too tall for a board even without its other versions' % it['lead'])
            k = max(fit)
            parts = [dict(it, html=P.item_html(ctx, it, vers=v[:k], more=k < m), h=mains[k])]
            a = k
            while a < m:
                ok = [b for b in range(a + 1, m + 1) if conts[(a, b)] <= LIM]
                if not ok: die('a version of %s is too tall for a board' % it['lead'])
                b = max(ok)
                parts.append(dict(it, html=P.item_html(ctx, it, vers=v[a:b], cont=True, more=b < m), h=conts[(a, b)], cont=True))
                a = b
            i = q['items'].index(it)
            q['items'][i:i + 1] = parts
            print('split %s into %d cards' % (it['lead'], len(parts)))

    sec = {}   # section name -> list of boards
    sec['cover'] = []
    sec['howto'] = ['@@HOWTO@@']
    sec['overview'] = [P.b_overview(ctx)]
    sec['tables'] = P.b_topic_tables(ctx)
    sec['mindmap'] = [P.b_mindmap(ctx)]
    qkeys = []
    for q in qsecs:
        items = q['items']; hs = [it['h'] for it in items]
        pages = balanced(hs, H, 2, GAP)
        print('%s: %d cards, %d boards, fill %s' % (q['title'], len(hs), len(pages), ['%d%%' % (100 * f) for f in fills(pages, hs, H, GAP)]))
        if layout == 'groups':
            L = q['L']
            bl = [P.b_group_opener(ctx, L)]
            fillers = [(P.tip_html(ctx, L), res['tipA'][0]), (P.timeline_html(ctx, L), res['tipA'][1])] if L == 'A' else []
            fillers = [f for f in fillers if f[0]]
            for n, pg in enumerate(pages, 1):
                tips = {}
                colh = [sum(hs[i] for i in c) + GAP * max(0, len(c) - 1) for c in pg]
                if fillers and max(colh) / H < 0.8:
                    k = min(range(len(colh)), key=lambda j: colh[j])
                    if colh[k] + GAP + fillers[0][1] <= H: tips[k] = fillers.pop(0)[0]
                bl.append(P.b_questions(ctx, L, [[items[i] for i in col] for col in pg], 2, n, len(pages), tips))
        else:
            bl = [P.b_run_opener(ctx, q['run'])]
            for n, pg in enumerate(pages, 1):
                bl.append(P.b_run_questions(ctx, [[items[i] for i in col] for col in pg], n, len(pages)))
        sec[q['key']] = bl; qkeys.append((q['key'], q['title']))
    qroad = [q['title'] for q in qsecs]
    aroad = ['Most and least asked', 'How the paper has changed'] + (['The long-question patients'] if ('A' in groups and cur.get('group_a')) else []) + ['Gone quiet, and hot now'] + (['Every difference question'] if cur.get('differences') else []) + (['Links between questions'] if cur.get('families') or cur.get('bridges') else []) + (['Never asked yet (added)'] if cur.get('missing') else []) + ['The night before: top %d' % ntop]
    sec['analysis'] = [P.b_analysis_opener(ctx, aroad), P.b_most_least(ctx), P.b_trends(ctx)] + ([P.b_group_a(ctx)] if 'A' in groups and cur.get('group_a') else []) + [P.b_due(ctx)] + (P.b_differences(ctx) if cur.get('differences') else [])
    # links between questions: families measured at full width, paged so no board overflows and the boards stay even
    fams = cur.get('families', [])
    fparts = [[fams[i] for c in pg for i in c] for pg in balanced(res['fams'], bh + 1, 1, 14)] if fams else []  # fixed blocks, measured exactly: the full body height (+1px for rounding)
    print('families: %d boards, heights %s, body %.1f' % (len(fparts), [round(h, 1) for h in res['fams']], bh))
    has_cc = any(all(i.rsplit('-', 1)[0] in codes for i in c['ids']) for c in merges['close_calls'])
    sec['links'] = [P.b_links(ctx, f, n, len(fparts)) for n, f in enumerate(fparts, 1)] + (P.b_bridges(ctx) if cur.get('bridges') or has_cc else [])
    sec['missing'] = [P.b_missing(ctx)] if cur.get('missing') else []
    # last night: top cards in 2 columns; the "next" panel flows in as the last item of the sequence
    th = res['top'] + ([res['nextc'][0]] if next_keys else [])
    items = top_keys + (['@next'] if next_keys else [])
    tp = balanced(th, H, 2, 14)
    # a board whose legend wraps to two lines has a shorter body: page again with that height
    keys_of = lambda pg: [k for c in pg for i in c for k in (next_keys if items[i] == '@next' else [items[i]])]
    secs_of = lambda pg: [s for s in cur['sections'] if any(ctx['top_by_key'][k][0] is s for k in keys_of(pg))]
    Hn = min([H] + [h - 6 for h in asyncio.run(body_heights([P.legend(secs_of(pg)) for pg in tp]))])
    if Hn < H: tp = balanced(th, Hn, 2, 14)
    print('top cards: %d boards' % len(tp))
    nb = []
    for n, pg in enumerate(tp, 1):
        cols = [[items[i] for i in col] for col in pg]
        nb.append(P.b_last_night(ctx, cols, n, len(tp)))
    sec['night'] = nb
    has_ga = 'A' in groups and bool(cur.get('group_a'))
    qroad_c = qroad if len(qroad) <= 5 else ['Questions, chapter by chapter (%d)' % len(codes)]
    road = ['How to read', 'All of %s' % data['title'].lower(), 'Topics, groups, years', 'Mind map'] + qroad_c + ['Most and least asked', 'Trends'] + \
           (['Long-question patients'] if has_ga else []) + ['Gone quiet, hot now'] + (['Differences'] if cur.get('differences') else []) + \
           (['Links'] if sec['links'] else []) + (['Never asked yet'] if sec['missing'] else []) + ['The night before']
    sec['cover'] = [P.b_cover(ctx, road)]

    order = ['cover', 'howto', 'overview', 'tables', 'mindmap'] + [k for k, _ in qkeys] + ['analysis', 'links', 'missing', 'night']
    first = {}; n = 1
    for k in order:
        first[k] = n; n += len(sec[k])
    label = {'overview': 'All of %s' % data['title'].lower(), 'tables': 'Topics, groups and years', 'mindmap': 'Mind map', 'analysis': 'Analysis: trends, patients, due topics, differences',
             'links': 'Links between questions', 'missing': 'Never asked yet (added)', 'night': 'The night before: top %d' % ntop}
    contents = [(label[k], 'BOARD %d' % first[k]) for k in ['overview', 'tables', 'mindmap']] + \
               [(t, 'BOARD %d' % first[k]) for k, t in qkeys] + \
               [(label[k], 'BOARD %d' % first[k]) for k in ['analysis', 'links', 'missing', 'night'] if sec[k]]
    sample = cur.get('howto_sample') or max(ctx['entries'][groups[-1]], key=lambda e: (len(e.ids), e.recent, e.asks)).lead
    sec['howto'] = [P.b_howto(ctx, sample, contents)]
    B = [b for k in order for b in sec[k]]
    for i in range(len(B)): B[i] = B[i].replace('@@N@@', '%02d' % (i + 1), 1)
    B[0] = '<link rel="stylesheet" href="file://%s/pyq.css">\n' % HERE + B[0]
    # every entry must be on a question board exactly once
    shown = re.findall(r'data-qid="([^"]+)"', ''.join(b for k, _ in qkeys for b in sec[k]))
    want = [e.lead for L in groups for e in ctx['entries'][L]]
    assert sorted(shown) == sorted(want), 'entries missing or doubled on question boards'
    allq = ''.join(B)
    for m in re.finditer(r'class="pyq-ref"><b>REF</b> ([^<]*)<', allq):
        assert not re.search(r'\b\d{2,4}\b', m.group(1)), ('page number left in a REF', m.group(1))
    mod = os.path.join(WORK, '_pyq_boards.py')
    open(mod, 'w').write('import json\nB = json.load(open(%r))\n' % os.path.join(WORK, '_pyq_boards.json'))
    json.dump(B, open(os.path.join(WORK, '_pyq_boards.json'), 'w'))
    print('entries %d · questions %d · boards %d' % (len(want), ctx['stats']['n_total'], len(B)))
    cmd = [sys.executable, os.path.join(KIT, 'render.py'), WORK, '_pyq_boards', out_pdf] + (['--png'] if '--png' in sys.argv else [])
    r = subprocess.run(cmd, capture_output=True, text=True); print(r.stdout.strip()); print(r.stderr.strip()[-2000:])
    if '--no-qa' not in sys.argv:
        q = subprocess.run([sys.executable, os.path.join(KIT, 'qa.py'), WORK], capture_output=True, text=True); print(q.stdout.strip()[-6000:]); print(q.stderr.strip()[-2000:])
    print('PDF:', out_pdf)


if __name__ == '__main__':
    main()
