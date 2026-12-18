"""PYQ boards on the Casebook design kit. build.py drives this; nothing here reads files on its own.

Data (per subject folder of this repo, e.g. pathology/):
  questions.json  every question, verbatim, with sessions and cleaned topic refs (no page numbers)
  merges.json     clusters of repeat questions (one chapter + one group each) and close calls kept apart
  blocks.json     blocks (general, haematology, ...) and chapter aliases
  topics/<key>.json  curated content for one block: topic map, mind map, links, differences, gaps, picks
"""
import html, re, collections

E = lambda s: html.escape(str(s), quote=False)
GROUP_NAME = {'A': 'Long questions', 'B': 'Comment on', 'C': 'Answer the following', 'D': 'Short notes'}
# one short word per group label, for bar labels; set_groups() switches both to the subject's own groups
WORD_OF = {'Long questions': 'LONG', 'Comment on': 'COMMENT', 'Answer the following': 'ANSWER', 'Short notes': 'NOTE',
           'Differences': 'DIFF', 'Explain why': 'EXPLAIN', 'Mechanism of action': 'MOA'}
GROUP_WORD = {L: WORD_OF[n] for L, n in GROUP_NAME.items()}


def set_groups(data):
    """use the subject's own group labels (questions.json) instead of pathology's"""
    names = {}
    for c in data['chapters']:
        for g in c['groups']:
            if g.get('label'): names.setdefault(g['letter'], g['label'])
    for L, n in names.items():
        GROUP_NAME[L] = n
        GROUP_WORD[L] = WORD_OF.get(n, n.split()[0].upper())
STATE = {'meta': 'PYQ', 'tabs': [], 'recent_from': 2022}


# ============================================================ data model
class Entry:
    """One question to prepare: a single question or a merged cluster (lead first)."""
    def __init__(self, bank, ids, cluster=None):
        self.ids = ids; self.lead = ids[0]; self.cluster = cluster
        q = bank.q[self.lead]; self.q = q
        self.chapter, self.group = q['chapter'], q['group']
        self.sessions = [s for i in ids for s in bank.q[i]['sessions']]
        self.asks = len(self.sessions)
        self.years = sorted({s['year'] for s in self.sessions if s['year']})
        self.recent = any(y >= STATE['recent_from'] for y in self.years)


class Bank:
    def __init__(self, data, merges):
        self.data = data; self.q = data['questions']; self.merges = merges
        self.lead_of, self.cluster_of = {}, {}
        for c in merges['clusters']:
            for i in c['ids']:
                assert i not in self.lead_of, i
                self.lead_of[i] = c['ids'][0]; self.cluster_of[i] = c
        self.chapter = {c['code']: c for c in data['chapters']}

    def entries(self, code, letter=None):
        out = []
        for g in self.chapter[code]['groups']:
            if letter and g['letter'] != letter: continue
            for qid in g['ids']:
                lead = self.lead_of.get(qid, qid)
                if lead != qid: continue
                c = self.cluster_of.get(qid)
                out.append(Entry(self, c['ids'] if c else [qid], c))
        return out

    def lead(self, qid): return self.lead_of.get(qid, qid)


def marks_parts(m):
    nums = [int(x) for x in re.findall(r'\d+', m or '')]
    return nums


# ============================================================ small components
def badge(qid, cls=''):
    pre, _, rest = qid.rpartition('-')
    return '<span class="pyq-id %s"><i>%s-</i><b>%s</b></span>' % (cls, E(pre), E(rest))


def stars(asks):
    n = 3 if asks >= 3 else asks
    return '<span class="pyq-stars" aria-label="asked %d times">%s</span>' % (asks, ''.join(
        '<i class="cb-star%s"></i>' % ('' if k < n else ' pyq-off') for k in range(3)))


def year_label(s):
    return s['label'].upper() if not s['year'] else s['label']


def year_chip(s, small=False):
    cls = 'pyq-yr'
    if not s['year']: cls += ' pyq-sup'
    elif s['year'] >= STATE['recent_from']: cls += ' pyq-hot'
    return '<span class="%s">%s</span>' % (cls, E(year_label(s)))


def asked(n, label='ASKED'):
    return '<span class="pyq-asked"><span>%s</span><b>%d×</b></span>' % (label, n)


def new_mark(e):
    return '<span class="pyq-new">RECENT</span>' if e.recent else ''


def topic_chip(topic, section, asks):
    return '<span class="pyq-topic cb-%s">%s<small>TOPIC %d×</small></span>' % (section['colour'] if section['colour'] != 'grey' else 'plain pyq-grey', E(topic['short']), asks)


def colour_cls(section):
    return 'cb-plain pyq-grey' if section['colour'] == 'grey' else 'cb-' + section['colour']


def q_text(q, with_subs=True):
    """exact wording: stem + marks + hint, then sub-parts a) b) c) inline (for the small versions)"""
    t = E(q['stem'])
    if q['marks']: t += ' ' + E(q['marks'])
    if q['hint']: t += ' ' + E(q['hint'])
    if with_subs and q['subs']:
        t += ' ' + ' '.join('<span class="pyq-l">%s)</span>%s' % ('abcdefgh'[k], E(s)) for k, s in enumerate(q['subs']))
    return t.strip()


# ============================================================ the question card
def version_html(bank, i):
    v = bank.q[i]
    return '<div class="pyq-v"><span class="pyq-v-tag">%s%s</span><p>%s</p></div>' % (badge(i, 'pyq-sm'), ''.join(year_chip(s) for s in v['sessions']), q_text(v))


def card(bank, e, ctx, pins=None, vers=None, cont=False, more=False):
    """pins: optional {part: number} for the how-to board (numbered markers on the card's parts).
    vers: the versions to list under the question (default: all). cont: a continuation card holding only versions.
    more: the versions go on in a continuation card."""
    d = pins or {}
    sec, top = ctx['topic_of'][e.lead]
    tasks = ctx['topic_stats'][top['key']]['asks']
    q = e.q
    vlist = e.ids[1:] if vers is None else list(vers)
    if cont:
        head = ('<header class="pyq-q-top">%s<span class="pyq-new" style="background:var(--white)">CONTINUED</span>%s</header>' % (badge(e.lead), topic_chip(top, sec, tasks)))
        also = '<div class="pyq-also"><p class="pyq-also-h">ALSO ASKED AS, CONTINUED</p>%s%s</div>' % (''.join(version_html(bank, i) for i in vlist),
            '<p class="pyq-also-h" style="text-align:right">MORE IN THE NEXT CARD</p>' if more else '')
        return '<article class="pyq-q pyq-cont %s">%s%s</article>' % (colour_cls(sec), head, also)
    pin = lambda k: ('<span class="pyq-pin">%d</span>' % d[k]) if k in d else ''
    att = lambda k: ''
    head = ('<header class="pyq-q-top">' + pin('id') + badge(e.lead) + pin('stars') + stars(e.asks) + ((pin('new') + new_mark(e)) if e.recent else '') +
            pin('topic') + topic_chip(top, sec, tasks) + '<span style="margin-left:auto;display:inline-flex;align-items:center">%s%s</span>' % (pin('asked'), asked(e.asks)) + '</header>')
    stem = E(q['stem'])
    if q['hint']: stem += ' <span class="pyq-hint">%s</span>' % E(q['hint'])
    body = '<p class="pyq-stem">%s%s</p>' % (pin('stem'), stem)
    mk = marks_parts(q['marks'])
    per_sub = len(mk) == len(q['subs']) and len(mk) > 0
    if q['subs']:
        lis = []
        for k, s in enumerate(q['subs']):
            ref = q['sub_topics'].get(str(k))
            extra = ('<span class="pyq-ref" style="display:block;margin-top:2px"><b>REF</b> %s</span>' % E(', '.join(ref))) if ref else ''
            lis.append('<li><span class="pyq-l">%s)</span><span>%s%s</span>%s</li>' % (
                'abcdefgh'[k], E(s), extra, ('<span class="pyq-mk">%d</span>' % mk[k]) if per_sub else '<span></span>'))
        body += '<ol class="pyq-subs">%s</ol>' % ''.join(lis)
    # years of the lead + topic refs + marks
    lead_sessions = q['sessions']
    refs = []
    for i in e.ids:
        for t in bank.q[i]['topics']:
            if t not in refs: refs.append(t)
    meta = '<div class="pyq-meta">%s%s%s%s</div>' % (pin('years'), ''.join(year_chip(s) for s in lead_sessions),
        ((' <span class="pyq-ref"><b>REF</b> %s</span>' % E(', '.join(refs))) if refs else '') + ((' <span class="pyq-ref"><b>FITS</b> %s</span>' % E(q['fits'])) if q['fits'] else ''),
        ('<span class="pyq-marks">%d MARKS%s</span>' % (sum(mk), '' if per_sub else ' · ' + '+'.join(map(str, mk)))) if mk else '')
    also = ''
    if vlist or more:
        also = '<div class="pyq-also"><p class="pyq-also-h">%sALSO ASKED AS</p>%s%s</div>' % (pin('also'), ''.join(version_html(bank, i) for i in vlist),
            '<p class="pyq-also-h" style="text-align:right">MORE VERSIONS IN THE NEXT CARD</p>' if more else '')
    cls = 'pyq-q %s%s' % (colour_cls(sec), ' pyq-long' if e.group == 'A' else '')
    return '<article class="%s" data-qid="%s">%s%s%s%s</article>' % (cls, e.lead, head, body, meta, also)


# ============================================================ boards
def tabs(on):
    on = on if isinstance(on, (list, tuple)) else [on]
    return '<nav class="cb-tabs">' + ''.join('<span class="cb-tab pyq-tab%s">%s</span>' % (' cb-on' if k in on else '', n) for k, n in STATE['tabs']) + '</nav>'


def board(mid, tab, title, aside, body, foot='', cls='', body_cls=''):
    return '''<div class="cb-board %s">
  <div class="cb-board-meta"><span>%s</span><span>%s</span><span>BOARD @@N@@ / @@TOTAL@@</span></div>
  <header class="cb-board-head"><h1 class="cb-title">%s</h1>%s</header>
  <main class="cb-board-body %s" data-cb-arrows>
%s
  </main>
  <footer class="cb-board-foot">%s</footer>
  %s
</div>''' % (cls, STATE['meta'], mid, title, ('<p class="cb-board-aside">%s</p>' % aside) if aside else '', body_cls, body, foot, tabs(tab))


def night(mid, main, take, road, orb=(980, -240, -320)):
    w, r, t = orb
    return '''<div class="cb-board cb-night">
  <span class="cb-orb" style="width:%dpx;height:%dpx;right:%dpx;top:%dpx"></span>
  <div class="cb-board-meta"><span>%s</span><span>%s</span><span>BOARD @@N@@ / @@TOTAL@@</span></div>
  <div class="cb-cover-main">%s</div>
  <div class="cb-cover-foot">
    <p class="cb-cover-take">%s</p>
    <ol class="cb-road">%s</ol>
  </div>
</div>''' % (w, w, r, t, STATE['meta'], mid, main, take, ''.join('<li>%s</li>' % x for x in road))


def star_key():
    return ('<span class="pyq-starkey"><span>%s 1×</span><span>%s 2×</span><span>%s 3×+</span><span><span class="pyq-new">RECENT</span> %d ON</span></span>' % (
        stars(1), stars(2), stars(3), STATE['recent_from']))


def legend(sections, extra=True):
    keys = ''.join('<span class="cb-key %s">%s</span>' % (colour_cls(s), E(s['short'].upper())) for s in sections)
    return '<div class="cb-legend">%s</div>%s' % (keys, star_key() if extra else '')


# ============================================================ context: everything the boards need
def year_key(s):
    if not s['year']: return None
    return '%dS' % s['year'] if s['supple'] else str(s['year'])


def make_ctx(bank, blocks, cur):
    codes = cur['chapters']
    ctx = {'bank': bank, 'cur': cur, 'blocks': blocks, 'codes': codes, 'sections': cur['sections']}
    STATE['recent_from'] = cur.get('recent_from', 2022)
    block_ids = [i for c in codes for g in bank.chapter[c]['groups'] for i in g['ids']]
    topic_of, sec_by_key, top_by_key = {}, {}, {}
    for s in cur['sections']:
        sec_by_key[s['key']] = s
        for t in s['topics']:
            top_by_key[t['key']] = (s, t)
            for i in t['ids']:
                assert i not in topic_of, ('ID in two topics', i)
                topic_of[i] = (s, t)
    missing = [i for i in block_ids if i not in topic_of]
    extra = [i for i in topic_of if i not in block_ids]
    assert not missing and not extra, ('topic map must hold every ID of the block exactly once', missing, extra)
    ctx.update(topic_of=topic_of, sec_by_key=sec_by_key, top_by_key=top_by_key, block_ids=block_ids)
    # year columns: every dated paper label in the subject, in time order (2024 Supple sits after 2024)
    cols = sorted({year_key(s) for q in bank.q.values() for s in q['sessions'] if s['year']}, key=lambda k: (int(k[:4]), k))
    ctx['year_cols'] = cols
    # entries
    ctx['groups'] = [g['letter'] for c in codes for g in bank.chapter[c]['groups']]
    ctx['groups'] = sorted(set(ctx['groups']))
    ctx['entries'] = {L: [e for c in codes for e in bank.entries(c, L)] for L in ctx['groups']}
    allent = [e for L in ctx['groups'] for e in ctx['entries'][L]]
    ctx['entry_of'] = {i: e for e in allent for i in e.ids}
    # topic stats
    ts = {}
    for s in cur['sections']:
        for t in s['topics']:
            ses = [x for i in t['ids'] for x in bank.q[i]['sessions']]
            yrs = sorted({x['year'] for x in ses if x['year']})
            yc = collections.Counter(year_key(x) for x in ses if x['year'])
            ts[t['key']] = {'asks': len(ses), 'ids': t['ids'], 'years': yrs, 'yc': yc, 'last': max(yrs) if yrs else None,
                            'supple': sum(1 for x in ses if not x['year'] and x['supple']), 'noyear': sum(1 for x in ses if not x['year'] and not x['supple']),
                            'groups': collections.Counter(bank.q[i]['group'] for i in t['ids']), 'dated': sum(1 for x in ses if x['year']),
                            'leads': sorted({ctx['entry_of'][i].lead for i in t['ids']}, key=lambda i: block_ids.index(i))}
    ctx['topic_stats'] = ts
    ctx['stats'] = flat_stats(ctx)
    return ctx


def flat_stats(ctx):
    bank, cur = ctx['bank'], ctx['cur']
    st = {}
    ids = ctx['block_ids']
    sec = lambda i: ctx['topic_of'][i][0]['key']
    ses = [(i, s) for i in ids for s in bank.q[i]['sessions']]
    st['n_total'] = len(ids); st['n_asks'] = len(ses)
    st['n_entries'] = sum(len(v) for v in ctx['entries'].values())
    dated = [(i, s) for i, s in ses if s['year']]
    st['n_dated'] = len(dated); st['n_supple'] = sum(1 for i, s in ses if not s['year'] and s['supple'])
    st['p1_dated'] = sum(1 for i, s in dated if s['paper'] == 1); st['p2_dated'] = sum(1 for i, s in dated if s['paper'] == 2)
    st['n_papers'] = len({(s['year'], s['supple'], s['paper']) for i, s in dated})
    st['first_year'] = min(s['year'] for i, s in dated); st['last_year'] = max(s['year'] for i, s in dated)
    rf = STATE['recent_from']; e0, e1 = cur['early']; l0, l1 = cur['late']
    periods = {'early': lambda y: e0 <= y <= e1, 'late': lambda y: l0 <= y <= l1, 'recent': lambda y: y >= rf}
    for s in cur['sections']:
        k = s['key']
        st['sec_' + k] = sum(1 for i, x in ses if sec(i) == k)
        st['supple_' + k] = sum(1 for i, x in ses if sec(i) == k and not x['year'] and x['supple'])
        for p, f in periods.items():
            st['%s_%s' % (p, k)] = sum(1 for i, x in dated if sec(i) == k and f(x['year']))
    for p, f in periods.items():
        st[p + '_n'] = sum(1 for i, x in dated if f(x['year']))
    years = sorted({x['year'] for i, x in dated})
    for y in years:
        here = [(i, x) for i, x in dated if x['year'] == y]
        st['y%d_n' % y] = len(here); st['y%dall_n' % y] = len(here)
        for s in cur['sections']:
            st['y%dall_%s' % (y, s['key'])] = sum(1 for i, x in here if sec(i) == s['key'])
        for L in 'ABCD':
            st['y%d_g%s' % (y, L)] = sum(1 for i, x in here if bank.q[i]['group'] == L)
    dcount = lambda y: st.get('y%d_gD' % y, 0)
    early_d = [dcount(y) for y in years if y < rf]; rec_d = [dcount(y) for y in years if y >= rf]
    if early_d: st['d_early_min'], st['d_early_max'] = min(early_d), max(early_d)
    if rec_d: st['d_recent_min'], st['d_recent_max'] = min(rec_d), max(rec_d)
    sup = [i for i, x in ses if not x['year'] and x['supple']]
    st['supple_entry_repeat'] = sum(1 for i in sup if any(y['year'] for y in ctx['entry_of'][i].sessions))
    st['supple_topic_repeat'] = sum(1 for i in sup if any(y['year'] for j in ctx['topic_of'][i][1]['ids'] for y in bank.q[j]['sessions']))
    top3 = sorted((st['sec_' + s['key']] for s in cur['sections']), reverse=True)[:3]
    st['top3'] = sum(top3)
    return st


def ranked_topics(ctx):
    ts = ctx['topic_stats']
    return sorted(ts, key=lambda k: (-ts[k]['asks'], -(ts[k]['last'] or 0), ctx['top_by_key'][k][1]['title']))


def entry_label(ctx, qid):
    """short words for an ID in lists: the topic short name"""
    return ctx['topic_of'][qid][1]['short'] if qid in ctx['topic_of'] else ''


# ============================================================ board: cover
def b_cover(ctx, road):
    st, cur = ctx['stats'], ctx['cur']
    stats_row = ('<div class="pyq-cover-stats">' + ''.join('<div><b>%s</b><span>%s</span></div>' % x for x in [
        (st['n_total'], 'QUESTIONS'), (st['n_entries'], 'TO PREPARE'), (st['n_papers'], 'DATED PAPERS')] + ([(st['n_supple'], 'SUPPLEMENTARY')] if st['n_supple'] else [])) + '</div>')
    main = ('<p class="cb-cover-kicker">%s</p><h1 class="cb-poster" style="font-size:210px">%s</h1>%s' % (cur['cover']['kicker'], cur['cover']['poster'], stats_row))
    take = ('%d questions from your papers (%d–%d and the supplementary set), folded into %d to prepare. '
            'Every question is in the PDF’s own words. There are no answers here.' % (st['n_total'], st['first_year'], st['last_year'], st['n_entries']))
    return night('PREVIOUS-YEAR QUESTIONS', main, take, road)


# ============================================================ board: how to read
def b_howto(ctx, sample_id, contents):
    bank = ctx['bank']; e = ctx['entry_of'][sample_id]
    order = ['id', 'stars'] + (['new'] if e.recent else []) + ['topic', 'asked', 'stem', 'years', 'also']
    pins = {k: n for n, k in enumerate(order, 1)}
    c = card(bank, e, ctx, pins)
    num = e.lead.rsplit('-', 1)[1]
    text = {'id': '<b>ID.</b> %s = %s, Group %s, question %s in your PDF. A merged question keeps the ID of its first version.' % (
                e.lead, E(bank.chapter[e.chapter]['title']), e.group, num[1:]),
            'stars': '<b>Stars:</b> how often this question came. One star once, two twice, three for three times or more.',
            'new': '<b>RECENT:</b> asked in %d or later.' % STATE['recent_from'],
            'topic': '<b>Topic</b>, coloured by area, and how often the whole topic came across all groups.',
            'asked': '<b>Asked:</b> every paper that asked this question, all versions together.',
            'stem': '<b>The question</b> in the PDF’s exact words. <span style="white-space:nowrap">[= …]</span> marks a typo in the original.',
            'years': '<b>Paper.</b> Yellow = %d on; dashed = undated supplementary question. REF = the red topic note in your PDF.' % STATE['recent_from'],
            'also': '<b>Also asked as:</b> every other version, in its own words, with its own ID and paper.'}
    keyl = '<ol class="pyq-keylist">%s</ol>' % ''.join('<li><span class="pyq-pin">%d</span><span>%s</span></li>' % (n, text[k]) for n, k in enumerate(order, 1))
    groups = ''.join('<div class="pyq-letter">%s</div><p><b>%s.</b> %d questions, %d to prepare.</p>' % (
        L, GROUP_NAME[L], sum(len(x.ids) for x in ctx['entries'][L]), len(ctx['entries'][L])) for L in ctx['groups'])
    cont = ''.join('<p style="display:flex;justify-content:space-between;gap:10px;font:400 15px/1.3 var(--font-sans)"><span>%s</span><b style="font:600 13px/1.3 var(--font-mono);white-space:nowrap">%s</b></p>' % (E(t), k) for t, k in contents)
    body = ('<section class="cb-col-6" style="display:grid;gap:18px;align-content:start">%s' % c +
            '<div class="pyq-panel" style="background:var(--white)"><h3>Four groups</h3><div class="pyq-kv">%s</div></div></section>' % groups +
            '<section class="cb-col-3" style="display:grid;gap:12px;align-content:start"><p class="cb-label">READ THE NUMBERS ON THE CARD</p>%s</section>' % keyl +
            '<section class="cb-col-3" style="display:grid;gap:14px;align-content:start"><div class="pyq-panel" style="background:var(--white)"><h3>In this PDF</h3>%s</div>' % cont +
            '<div class="pyq-panel" style="background:var(--white)"><h3>Colour = area</h3><div class="pyq-kv">%s</div></div></section>' % ''.join(
                '<span class="pyq-swatch %s"></span><p>%s</p>' % (colour_cls(x), E(x['title'])) for x in ctx['sections']))
    return board('HOW TO READ', 'map', 'How to read a question card', 'Every card is built the same way.', body,
                 '<div class="cb-legend"><span class="cb-key cb-key-pen">BLUE PINS: ON THIS BOARD ONLY</span></div>' + star_key())


# ============================================================ board: the whole subject
def b_overview(ctx):
    bank, blocks = ctx['bank'], ctx['blocks']
    rows = []; tot = collections.Counter()
    total_q = len(bank.q)
    for b in blocks['blocks']:
        rows.append('<tr class="pyq-blk"><td colspan="9">%s</td></tr>' % E(b['title'].upper()))
        for code in b['chapters']:
            ch = bank.chapter[code]
            per = {g['letter']: len([1 for e in bank.entries(code, g['letter'])]) for g in ch['groups']}
            nq = sum(len(g['ids']) for g in ch['groups']); ne = sum(per.values())
            asks = sum(len(bank.q[i]['sessions']) for g in ch['groups'] for i in g['ids'])
            for L in 'ABCD': tot[L] += per.get(L, 0)
            tot['q'] += nq; tot['e'] += ne; tot['a'] += asks
            me = code in ctx['codes']
            cells = ''.join('<td class="pyq-num">%s</td>' % (per[L] if L in per else '<span style="color:var(--line)">–</span>') for L in 'ABCD')
            rows.append('<tr class="%s"><td class="pyq-name">%s</td><td class="pyq-num">%s</td>%s<td class="pyq-big">%d</td><td class="pyq-num">%d</td><td><span class="pyq-share"><i style="width:%.1f%%"></i></span></td></tr>' % (
                'pyq-me' if me else '', E(ch['title']), code, cells, ne, nq, 100.0 * nq / max(1, max_chapter(bank))))
    rows.append('<tr class="pyq-total"><td class="pyq-name">All of %s</td><td></td>%s<td class="pyq-big">%d</td><td class="pyq-num">%d</td><td class="pyq-num" style="text-align:left">%d papers asked</td></tr>' % (
        E(bank.data['title'].lower()), ''.join('<td class="pyq-num">%d</td>' % tot[L] for L in 'ABCD'), tot['e'], tot['q'], len({(s['year'], s['supple'], s['paper']) for q in bank.q.values() for s in q['sessions'] if s['year']})))
    table = ('<table class="pyq-ot"><thead><tr><th rowspan="2" style="text-align:left">CHAPTER</th><th rowspan="2">ID</th><th colspan="4" style="border-bottom:1px solid var(--line)">TO PREPARE, BY GROUP</th><th rowspan="2">TO PREPARE</th><th rowspan="2">QUESTIONS</th><th rowspan="2" style="text-align:left">SIZE</th></tr>'
             '<tr><th>A</th><th>B</th><th>C</th><th>D</th></tr></thead><tbody>%s</tbody></table>' % ''.join(rows))
    st = ctx['stats']
    side = ('<div class="cb-stats" style="--cb-cols:1">' +
            '<div class="cb-stat"><p class="cb-label">ALL OF %s</p><p class="cb-stat-num" style="font-size:92px">%d</p><p class="cb-stat-cap">questions in your PDF; %d to prepare once repeats are folded together.</p></div>' % (E(bank.data['title'].upper()), total_q, tot['e']) +
            '<div class="cb-stat" style="background:var(--pen-wash)"><p class="cb-label">THIS PDF · %s</p><p class="cb-stat-num" style="font-size:92px;color:var(--pen)">%d</p><p class="cb-stat-cap">questions, %d to prepare: %d%% of the subject.</p></div>' % (E(ctx['cur']['title'].upper()), st['n_total'], st['n_entries'], round(100.0 * st['n_total'] / total_q)) +
            '</div>' +
            '<div class="pyq-panel" style="background:var(--white)"><p><b>To prepare</b> counts a merged question once. Repeats were folded only inside the same chapter and the same group.</p>'
            '<p><b>Groups.</b> %s.</p></div>' % ' · '.join('%s %s' % (L, GROUP_NAME[L].lower()) for L in 'ABCD' if L in GROUP_NAME))
    body = '<section class="cb-col-8">%s</section><section class="cb-col-4" style="display:grid;gap:16px;align-content:start">%s</section>' % (table, side)
    return board('THE WHOLE SUBJECT', 'map', 'All of %s at a glance' % E(bank.data['title'].lower()), 'Your PDF, chapter by chapter. This block is in blue.', body,
                 '<div class="cb-legend"><span class="cb-key cb-key-pen">THIS PDF</span><span>Size bar = questions in the chapter, against the largest chapter.</span></div>')


def max_chapter(bank):
    return max(sum(len(g['ids']) for g in ch['groups']) for ch in bank.data['chapters'])


# ============================================================ boards: topic tables with year strips
def year_head(k):
    return ("’" + k[2:4] + ('S' if k.endswith('S') else ''))


def topic_rows(ctx, s):
    rows = ['<tr class="pyq-sh %s"><td colspan="%d">%s%s · %d QUESTIONS</td></tr>' % (
        colour_cls(s), 9 + len(ctx['year_cols']), ('%d · ' % s['n']) if s['n'] else '', E(s['title'].upper()), ctx['stats']['sec_' + s['key']])]
    for t in s['topics']:
        x = ctx['topic_stats'][t['key']]
        g = ''.join('<td class="pyq-g%s">%s</td>' % ('' if x['groups'][L] else ' pyq-0', x['groups'][L] or '·') for L in 'ABCD')
        yc = ''
        for k in ctx['year_cols']:
            n = x['yc'].get(k, 0)
            rc = ' pyq-rc' if int(k[:4]) >= STATE['recent_from'] else ''
            yc += '<td class="pyq-yc%s">%s</td>' % (rc, ('<span class="pyq-dot">%s</span>' % (n if n > 1 else '')) if n else '<span class="pyq-dot pyq-empty"></span>')
        due = overdue(ctx, t['key'])
        rows.append('<tr class="%s"><td class="pyq-name">%s</td>%s<td class="pyq-tot">%d</td>%s<td class="pyq-sup">%s</td><td class="pyq-last">%s</td><td class="pyq-due">%s</td></tr>' % (
            colour_cls(s), E(t['short']), g, x['asks'], yc, x['supple'] or '·', ("’%02d" % (x['last'] % 100)) if x['last'] else '–', '<span>DUE</span>' if due else ''))
    return rows


def overdue(ctx, key):
    x = ctx['topic_stats'][key]
    return x['dated'] >= 2 and x['last'] is not None and x['last'] < ctx['cur']['overdue_before']


def b_topic_tables(ctx):
    secs = ctx['sections']; MAXR = 28
    total = sum(len(s['topics']) + 1 for s in secs)
    k = max(1, -(-total // MAXR))
    while True:
        target = total / k
        halves, cur, run = [], [], 0
        for s in secs:
            r = len(s['topics']) + 1
            if cur and (run + r > MAXR or (run + r / 2 > target and len(halves) < k - 1)): halves.append(cur); cur, run = [], 0
            cur.append(s); run += r
        if cur: halves.append(cur)
        if all(sum(len(s['topics']) + 1 for s in h) <= MAXR for h in halves): break
        k += 1
    head = ('<thead><tr><th style="text-align:left;padding-left:10px">TOPIC</th><th>A</th><th>B</th><th>C</th><th>D</th><th>ASKED</th>%s<th>SUPPLE</th><th>LAST</th><th></th></tr></thead>' %
            ''.join('<th class="%s">%s</th>' % ('pyq-rc' if int(k[:4]) >= STATE['recent_from'] else '', year_head(k)) for k in ctx['year_cols']))
    out = []
    for h, part in enumerate(halves):
        if not part: continue
        rows = [r for s in part for r in topic_rows(ctx, s)]
        dense = ' pyq-dense' if len(ctx['year_cols']) > 22 else ''
        body = '<section class="cb-col-12"><table class="pyq-tt%s">%s<tbody>%s</tbody></table></section>' % (dense, head, ''.join(rows))
        title = '%s, topic by topic <span class="pyq-range">%d OF %d</span>' % (E(ctx['cur']['title']), h + 1, len(halves))
        out.append(board('TOPICS × GROUPS × YEARS', 'map', title,
                         'Each row: how many questions in each group, how often in all, and the years it came.', body,
                         legend(part, extra=False) + ('<span style="font:500 13px/18px var(--font-mono);color:var(--ink-soft);text-align:right;max-width:640px">'
                         '<span class="pyq-dot" style="background:var(--ink);width:12px;height:12px"></span> ASKED THAT YEAR, NUMBER = MORE THAN ONCE · YELLOW = %d ON · ’24S = 2024 SUPPLEMENTARY · '
                         '<b style="color:var(--ink)">DUE</b> = CAME 2+ TIMES, NONE SINCE %d</span>' % (
                             STATE['recent_from'], ctx['cur']['overdue_before'] - 1))))
    return out


# ============================================================ board: mind map
ARROW_JS = r"""<script>
(function(){
  function box(el, root){ var x=0,y=0,n=el; while(n&&n!==root){x+=n.offsetLeft;y+=n.offsetTop;n=n.offsetParent;} return {cx:x+el.offsetWidth/2, cy:y+el.offsetHeight/2, w:el.offsetWidth, h:el.offsetHeight}; }
  function edge(b,tx,ty,pad){ var dx=tx-b.cx, dy=ty-b.cy; if(!dx&&!dy) return {x:b.cx,y:b.cy}; var hw=b.w/2+pad, hh=b.h/2+pad; var s=Math.min(dx?hw/Math.abs(dx):1e9, dy?hh/Math.abs(dy):1e9); return {x:b.cx+dx*s, y:b.cy+dy*s}; }
  function place(){
    document.querySelectorAll('[data-pyq-label]').forEach(function(el){
      var root = el.closest('[data-cb-arrows]'); var other = root.querySelector(el.getAttribute('data-cb-to')); if(!other) return;
      var a=box(el,root), b=box(other,root), S=edge(a,b.cx,b.cy,5), E2=edge(b,a.cx,a.cy,9);
      var dx=E2.x-S.x, dy=E2.y-S.y, L=Math.sqrt(dx*dx+dy*dy)||1, nx=-dy/L, ny=dx/L, bend=parseFloat(el.getAttribute('data-cb-bend'))||0, k=Math.min(L,320)*bend;
      var c1={x:S.x+dx*0.3+nx*k*1.15, y:S.y+dy*0.3+ny*k*1.15}, c2={x:S.x+dx*0.74+nx*k*0.7, y:S.y+dy*0.74+ny*k*0.7};
      var px=0.125*S.x+0.375*c1.x+0.375*c2.x+0.125*E2.x, py=0.125*S.y+0.375*c1.y+0.375*c2.y+0.125*E2.y;
      var lab = root.querySelector('.pyq-alab[data-for="'+el.id+'"]'); if(!lab){ lab=document.createElement('span'); lab.className='pyq-alab' + (/^[0-9]+$/.test(el.getAttribute('data-pyq-label')) ? ' pyq-num' : ''); lab.setAttribute('data-for', el.id); root.appendChild(lab); }
      lab.textContent = el.getAttribute('data-pyq-label'); lab.style.left = px+'px'; lab.style.top = py+'px';
    });
  }
  var orig = window.Casebook && window.Casebook.drawArrows;
  if (orig) window.Casebook.drawArrows = function(){ orig(); place(); };
  window.addEventListener('load', place);
})();
</script>"""


def mm_block(ctx, sk, mm, anc=''):
    s = ctx['sec_by_key'][sk]; ts = ctx['topic_stats']
    nodes = []
    for n, t in enumerate(s['topics'], 1):
        x = ts[t['key']]
        nodes.append('<div class="pyq-node%s"><span class="pyq-node-n">%s</span><span class="t">%s</span><b>%d×</b></div>' % (
            ' pyq-hot' if x['asks'] >= 5 else '', n if len(s['topics']) > 1 else '•', E(t['short']), x['asks']))
    note = mm.get('outside', {}).get(sk)
    return ('<section class="pyq-sec %s" id="mm-%s">%s<div class="pyq-sec-h">%s<h3>%s</h3><small>%d Q</small></div><div class="pyq-nodes" style="--pyq-c:%d">%s</div>%s</section>' % (
        colour_cls(s), sk, anc, ('<span class="pyq-sec-n">%d</span>' % s['n']) if s['n'] else '', E(s['short']), ctx['stats']['sec_' + sk],
        mm['node_cols'].get(sk, 2), ''.join(nodes), ('<p class="cb-small" style="font-size:13px">%s</p>' % E(note)) if note else ''))


def b_mindmap(ctx):
    mm = ctx['cur']['mindmap']; links = mm['links']
    out_of = collections.defaultdict(list)
    for n, l in enumerate(links, 1): out_of[l['from']].append((n, l))
    LANE = {'L': 'left:0;right:55%;', 'R': 'left:55%;right:0;'}
    into = collections.defaultdict(list)
    for n, l in enumerate(links, 1):
        if l.get('lane'): into[l['to']].append((n, l))
    def anc(sk):
        out = ''
        for n, l in out_of[sk]:
            tgt = ('#mmt-%d' % n) if l.get('lane') else ('#mm-' + l['to'])
            out += '<i class="pyq-anc" id="mml-%d" style="%s" data-cb-to="%s" data-cb-bend="%.2f" data-pyq-label="%d"></i>' % (n, LANE.get(l.get('lane'), ''), tgt, l.get('bend', 0), n)
        for n, l in into[sk]:
            out += '<i class="pyq-anc" id="mmt-%d" style="%s"></i>' % (n, LANE[l['lane']])
        return out
    cells, used = [], []
    for row in mm['rows']:
        for cell in row:
            span = 1
            if ':' in cell: cell, span = cell.split(':'); span = int(span)
            keys = cell.split('+'); used += keys
            inner = ''.join(mm_block(ctx, k, mm, anc(k)) for k in keys)
            st = 'grid-column:span %d;' % span
            if len(keys) > 1: inner = '<div style="display:grid;gap:12px;align-content:stretch;grid-template-rows:1fr auto">%s</div>' % inner
            cells.append('<div style="%sdisplay:grid">%s</div>' % (st, inner))
    body = '<div class="pyq-mmgrid">%s</div>' % ''.join(cells) + ARROW_JS
    key = ''.join('<span style="display:inline-flex;align-items:center;gap:7px"><span class="pyq-pin">%d</span><span><b style="font-weight:600">%s → %s</b> · %s</span></span>' % (
        n, E(l['a']), E(l['b']), E(l['why'])) for n, l in enumerate(links, 1))
    foot = '<div class="cb-legend" style="display:flex;flex-wrap:wrap;gap:6px 22px;font:400 13.5px/1.3 var(--font-sans)">%s</div>' % key
    return board('MIND MAP', 'map', E(mm['title']), E(mm['aside']), body, foot)


# ============================================================ night openers
def b_group_opener(ctx, L):
    ents = ctx['entries'][L]; nq = sum(len(e.ids) for e in ents)
    yrs = sorted({y for e in ents for y in e.years})
    sup = sum(1 for e in ents for s in e.sessions if not s['year'])
    c = collections.Counter(ctx['topic_of'][i][1]['key'] for e in ents for i in e.ids)
    road = ['%s <span style="color:var(--on-night-soft)">· %d</span>' % (E(ctx['top_by_key'][k][1]['short']), n) for k, n in c.most_common(8)]
    main = ('<p class="cb-cover-kicker">GROUP %s · %s</p><div style="display:flex;align-items:flex-end;gap:40px"><p class="pyq-opener-n">%s</p>'
            '<h1 class="pyq-opener-name">%s</h1></div>' % (L, E(GROUP_NAME[L].upper()), L, E(GROUP_NAME[L])))
    span = ('dated papers %d–%d' % (yrs[0], yrs[-1])) if yrs else 'no dated paper'
    take = ('%d questions, %d to prepare. They come from %s%s.' % (nq, len(ents), span, (' and %d supplementary question%s' % (sup, '' if sup == 1 else 's')) if sup else ''))
    return night('GROUP %s' % L, main, take, road, orb=(900, -200, -300))


def b_analysis_opener(ctx, road):
    main = ('<p class="cb-cover-kicker">AFTER THE QUESTIONS</p><h1 class="cb-poster" style="font-size:200px">WHAT THE<br>PAPERS SAY</h1>')
    n = ctx['cur'].get('top', {}).get('n', 15)
    take = 'Which topics come back, how the paper has changed, how questions link, what has never been asked, and the top %d to read the night before.' % n
    return night('ANALYSIS', main, take, road, orb=(1000, -260, -340))


# ============================================================ question boards (pages come from build.py)
def tip_html(ctx, L):
    ga = ctx['cur'].get('group_a')
    if L != 'A' or not ga: return ''
    steps = ''.join('<li>%s</li>' % E(p) for p in ga['pattern'])
    return ('<aside class="pyq-tip"><h3>How a long question is built</h3><p>Most cases give a patient, then ask these parts, roughly in this order:</p><ol>%s</ol><p>%s</p></aside>' % (
        steps, E(ga['notes'][0])))


def timeline_html(ctx, L):
    if L != 'A': return ''
    bank = ctx['bank']; rows = collections.OrderedDict()
    for e in ctx['entries']['A']:
        for i in e.ids:
            for s in bank.q[i]['sessions']:
                rows.setdefault((s['year'] or 9999, s['supple'], s['label']), []).append(i)
    body = ''.join('<div style="display:grid;grid-template-columns:150px 1fr;gap:10px;align-items:center;padding:5px 0;border-bottom:1px solid var(--line)"><span style="justify-self:start">%s</span><div style="display:flex;flex-wrap:wrap;gap:6px 10px">%s</div></div>' % (
        year_chip({'label': k[2], 'year': None if k[0] == 9999 else k[0], 'supple': k[1]}), ''.join(
            '<span style="display:inline-flex;gap:6px;align-items:center">%s<span style="font:400 14px/1.2 var(--font-sans)">%s</span></span>' % (badge(i, 'pyq-sm'), E(ctx['topic_of'][i][1]['short'])) for i in v))
        for k, v in sorted(rows.items()))
    return '<aside class="pyq-tip" style="background:var(--white)"><h3>When the long questions came</h3>%s</aside>' % body


def b_questions(ctx, L, cols, ncols, part, parts, tips=None):
    """cols: list of columns, each a list of items {html, lead, code}"""
    flat = [it['lead'] for col in cols for it in col]
    first, last = flat[0], flat[-1]
    rng = '%s – %s' % (first.rsplit('-', 1)[1], last.rsplit('-', 1)[1]) if first != last else first.rsplit('-', 1)[1]
    title = '%s <span class="pyq-range">%s · %d OF %d</span>' % (E(GROUP_NAME[L]), rng, part, parts)
    secs_here = []
    for q in flat:
        s = ctx['topic_of'][q][0]
        if s not in secs_here: secs_here.append(s)
    secs_here.sort(key=lambda s: ctx['sections'].index(s))
    tips = tips or {}
    body = '<div class="pyq-cols" style="--pyq-n:%d">%s</div>' % (ncols, ''.join(
        '<div class="pyq-col">%s%s</div>' % (''.join(it['html'] for it in col), tips.get(n, '')) for n, col in enumerate(cols)))
    return board('GROUP %s · %s' % (L, E(GROUP_NAME[L].upper())), L, title, '', body, legend(secs_here))


# ============================================================ analysis: most and least asked
def b_most_least(ctx):
    ts = ctx['topic_stats']; rank = ranked_topics(ctx)
    def bar_sub(k):
        t = ctx['top_by_key'][k][1]; x = ts[k]
        sub = ' · '.join('%s %d' % (GROUP_WORD[L], x['groups'][L]) for L in 'ABCD' if x['groups'][L])
        return (t['ids'][0].rsplit('-', 1)[0] + ' · ' + sub) if len(ctx['codes']) > 1 else sub
    # a bar is 52px, plus 18px for each extra line of its label (about 33 characters a line); keep to the body
    top, used = [], 0
    for k in rank[:14]:
        h = 52 + 18 * ((len(bar_sub(k)) - 1) // 33)
        if used + h > 800: break
        top.append(k); used += h
    mx = ts[top[0]]['asks']
    bars = []
    for k in top:
        s, t = ctx['top_by_key'][k]; x = ts[k]
        sub = bar_sub(k)
        bars.append('<div class="cb-bar %s" style="--cb-bar-name:270px"><div class="cb-bar-name">%s<small>%s</small></div><div class="cb-bar-track"><div class="cb-bar-fill" style="--v:%.1f%%;background:var(--cb-deep)"></div></div><div class="cb-bar-val" style="font-size:34px">%d</div></div>' % (
            colour_cls(s), E(t['short']), E(sub), 100.0 * x['asks'] / mx, x['asks']))
    once = [k for k in rank if ts[k]['asks'] == 1]
    once_html = ''.join('<span class="pyq-topic %s">%s<small>%s</small></span>' % (colour_cls(ctx['top_by_key'][k][0]), E(ctx['top_by_key'][k][1]['short']),
                        ("’%02d" % (ts[k]['last'] % 100)) if ts[k]['last'] else 'SUPPLE') for k in once)
    st = ctx['stats']
    secs = sorted(ctx['sections'], key=lambda s: -st['sec_' + s['key']])
    tiles = ''.join('<div class="cb-stat %s" style="padding:10px 12px"><p class="cb-label">%s</p><p class="cb-stat-num" style="font-size:54px">%d</p><p class="cb-stat-cap" style="font-size:13px">%d topic%s</p></div>' % (
        colour_cls(s), E(s['short'].upper()), st['sec_' + s['key']], len(s['topics']), '' if len(s['topics']) == 1 else 's') for s in secs)
    body = ('<section class="cb-col-7" style="display:grid;gap:12px;align-content:start"><p class="cb-label">THE %d MOST-ASKED TOPICS · %s</p><div class="cb-bars">%s</div></section>' % (len(top), ' · '.join('%s = %s' % (GROUP_WORD[L], ('GROUP ' + L) if L == 'A' else L) for L in 'ABCD' if L in GROUP_WORD), ''.join(bars)) +
            '<section class="cb-col-5" style="display:grid;gap:16px;align-content:start"><p class="cb-label">QUESTIONS PER AREA</p><div class="cb-stats" style="--cb-cols:3">%s</div>' % tiles +
            ('<div class="pyq-panel" style="background:var(--white)"><h3>Asked only once</h3><p>Each came a single time: lower priority, but quick to cover.</p><div class="cb-tagrow">%s</div></div></section>' % once_html if once else
             '<div class="pyq-panel" style="background:var(--white)"><h3>Asked only once</h3><p>None: every topic here came at least twice, so none is safe to skip.</p></div></section>'))
    return board('MOST AND LEAST ASKED', 'analysis', 'What comes again and again', 'Counts include every group and every version of a question.', body, legend(ctx['sections'], extra=False))


# ============================================================ analysis: trends
GCOL = {'A': 'var(--pen)', 'B': '#8f8e88', 'C': '#cfcdc5', 'D': 'var(--sand-shade)'}


def trend_svg(ctx):
    st = ctx['stats']; bank = ctx['bank']; cols = ctx['year_cols']
    counts = {k: collections.Counter() for k in cols}
    for i in ctx['block_ids']:
        for s in bank.q[i]['sessions']:
            k = year_key(s)
            if k: counts[k][bank.q[i]['group']] += 1
    W, H, L0, B0, T0 = 860, 330, 40, 276, 26
    mx = max(sum(c.values()) for c in counts.values()) or 1
    step = (W - L0 - 10) / len(cols); bw = step * 0.62; unit = (B0 - T0) / mx
    out = ['<svg viewBox="0 0 %d %d" role="img" aria-label="questions per paper by group">' % (W, H)]
    rf = [n for n, k in enumerate(cols) if int(k[:4]) >= STATE['recent_from']]
    if rf:
        x0 = L0 + rf[0] * step; out.append('<rect x="%.1f" y="%d" width="%.1f" height="%d" fill="var(--butter-soft)"/>' % (x0, T0 - 18, W - 10 - x0, B0 - T0 + 18))
        # band label at whichever end of the band has the lower bars, so it never sits on a bar's total
        first, last = sum(counts[cols[rf[0]]].values()), sum(counts[cols[-1]].values())
        if last < first: out.append('<text class="pyq-axb" x="%d" y="%d" text-anchor="end">%d ON</text>' % (W - 16, T0 - 4, STATE['recent_from']))
        else: out.append('<text class="pyq-axb" x="%.1f" y="%d">%d ON</text>' % (x0 + 6, T0 - 4, STATE['recent_from']))
    for v in range(0, mx + 1, 2):
        y = B0 - v * unit
        out.append('<line x1="%d" x2="%d" y1="%.1f" y2="%.1f" stroke="var(--line)" stroke-width="1"/>' % (L0, W - 10, y, y))
        out.append('<text class="pyq-ax" x="%d" y="%.1f" text-anchor="end" dominant-baseline="central">%d</text>' % (L0 - 8, y, v))
    for n, k in enumerate(cols):
        x = L0 + n * step + (step - bw) / 2; y = B0
        for g in 'DCBA':
            v = counts[k][g]
            if not v: continue
            h = v * unit; y -= h
            out.append('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" stroke="var(--ink)" stroke-width="1.5"/>' % (x, y, bw, h, GCOL[g]))
        out.append('<text class="pyq-ax" x="%.1f" y="%d" text-anchor="middle">%s</text>' % (x + bw / 2, B0 + 18, year_head(k)))
        tot = sum(counts[k].values())
        if tot: out.append('<text class="pyq-axb" x="%.1f" y="%.1f" text-anchor="middle">%d</text>' % (x + bw / 2, y - 8, tot))
    lx = L0
    for g in 'ABCD':
        out.append('<rect x="%d" y="%d" width="16" height="16" fill="%s" stroke="var(--ink)" stroke-width="1.5"/><text class="pyq-axb" x="%d" y="%d" dominant-baseline="central">GROUP %s</text>' % (lx, H - 22, GCOL[g], lx + 22, H - 14, g))
        lx += 120
    out.append('</svg>')
    return ''.join(out)


def fill(t, st):
    return t.format(**st)


def b_trends(ctx):
    st = ctx['stats']; cur = ctx['cur']
    ins = ''.join('<article class="cb-sheet cb-plain" style="background:var(--white);padding:10px 14px"><p class="cb-subhead" style="font-size:18px">%d · %s</p><p style="font:400 15px/1.42 var(--font-sans)">%s</p></article>' % (
        n, E(x['h']), E(fill(x['t'], st))) for n, x in enumerate(cur['insights'], 1))
    e0, e1 = cur['early']; l0, l1 = cur['late']
    rows = []
    for s in ctx['sections']:
        k = s['key']
        rows.append('<tr><th>%s</th><td>%d</td><td>%d</td><td>%d</td><td>%d</td></tr>' % (E(s['short'].upper()), st['early_' + k], st['late_' + k], st['recent_' + k], st['supple_' + k]))
    tbl = ('<table class="cb-table" style="background:var(--white)"><thead><tr><th>AREA</th><th>%d–%d<small>%d QUESTIONS</small></th><th>%d–%d<small>%d QUESTIONS</small></th><th>%d ON<small>%d QUESTIONS</small></th><th>SUPPLE<small>%d QUESTIONS</small></th></tr></thead><tbody>%s</tbody></table>' % (
        e0, e1, st['early_n'], l0, l1, st['late_n'], STATE['recent_from'], st['recent_n'], st['n_supple'], ''.join(rows)))
    body = ('<section class="cb-col-7" style="display:grid;gap:14px;align-content:start"><p class="cb-label">QUESTIONS PER PAPER, BY GROUP · ’24S = 2024 SUPPLEMENTARY</p><div class="pyq-chart">%s</div>%s</section>' % (trend_svg(ctx), tbl) +
            '<section class="cb-col-5" style="display:grid;gap:10px;align-content:start"><p class="cb-label">WHAT THE NUMBERS SAY</p>%s</section>' % ins)
    return board('TRENDS', 'analysis', 'How the paper has changed', ('Dated papers only in the chart; the %d undated supplementary questions are counted on the right of the table.' % st['n_supple']) if st['n_supple'] else 'Questions per paper, every group.', body,
                 '<div class="cb-legend"><span class="cb-key" style="--cb-fill:var(--pen)">GROUP A</span><span class="cb-key" style="--cb-fill:#8f8e88">GROUP B</span><span class="cb-key" style="--cb-fill:#cfcdc5">GROUP C</span><span class="cb-key" style="--cb-fill:var(--sand-shade)">GROUP D</span><span>Yellow band = %d on</span></div>' % STATE['recent_from'])


# ============================================================ analysis: Group A patients
def b_group_a(ctx):
    ga = ctx['cur']['group_a']; bank = ctx['bank']
    cards = []
    for a in ga['archetypes']:
        ids = ''.join('<span style="display:inline-flex;gap:5px;align-items:center">%s%s</span>' % (badge(i, 'pyq-sm'), ''.join(year_chip(s) for s in bank.q[i]['sessions'])) for i in a['ids'])
        cards.append('<article class="pyq-panel" style="background:var(--white);gap:8px"><h3 style="font-size:24px">%s</h3><div style="display:flex;flex-wrap:wrap;gap:6px 12px">%s</div><p class="cb-small" style="font-size:15px;color:var(--ink)"><b>Leads to:</b> %s</p></article>' % (
            E(a['who']), ids, E(a['leads'])))
    bars = []
    for qid, labs in ga['marks_labels'].items():
        q = bank.q[qid]; mk = marks_parts(q['marks']); assert len(mk) == len(labs) == len(q['subs']), qid
        tot = sum(mk); big = max(mk)
        segs = ''.join('<div class="%s" style="flex:%d 1 0"><b>%d</b><span>%s</span></div>' % ('pyq-big' if m == big else 'pyq-small', m, m, E(l)) for m, l in zip(mk, labs))
        bars.append('<div style="display:grid;grid-template-columns:96px 1fr;gap:12px;align-items:center">%s<div class="pyq-mbar">%s</div></div>' % (badge(qid), segs))
    steps = ''.join('<li class="cb-step"><div class="cb-step-head"><span class="cb-pill" style="font-size:14px">%s</span></div></li>' % E(p) for p in ga['pattern'])
    notes = ''.join('<p style="font:400 16px/1.45 var(--font-sans);margin:0">%s</p>' % E(n) for n in ga['notes'])
    nA = len(ctx['entries'].get('A', []))
    yrs = sorted({y for e in ctx['entries'].get('A', []) for y in e.years})
    body = ('<section class="cb-col-6" style="display:grid;gap:12px;align-content:start"><p class="cb-label">WHO THE LONG QUESTIONS ARE ABOUT</p>%s</section>' % ''.join(cards) +
            '<section class="cb-col-6" style="display:grid;gap:16px;align-content:start"><p class="cb-label">WHERE THE MARKS GO · EACH BLOCK IS ONE PART OF THE QUESTION</p>%s' % ''.join(bars) +
            '<div class="pyq-panel" style="background:var(--white)"><h3>How the case questions are built</h3><p>Most cases use these steps, roughly in this order.</p><ol class="cb-chain cb-down" style="gap:14px">%s</ol></div>' % steps +
            '<div class="pyq-panel" style="background:var(--butter-soft)">%s<p style="font:400 16px/1.45 var(--font-sans);margin:0">Dated long questions: %s.</p></div></section>' % (notes, ', '.join(map(str, yrs)) or 'none'))
    return board('GROUP A PATIENTS', 'analysis', 'The patients in the long questions', '%d long questions to prepare; yellow block = the part worth the most.' % nA, body,
                 '<div class="cb-legend"><span class="cb-key cb-key-marker">PART WORTH THE MOST MARKS</span><span>Numbers are the marks printed in your PDF.</span></div>')


# ============================================================ analysis: due topics and gaps
def strip(ctx, key, size=22):
    x = ctx['topic_stats'][key]; out = []
    for k in ctx['year_cols']:
        n = x['yc'].get(k, 0)
        rc = int(k[:4]) >= STATE['recent_from']
        out.append('<span style="display:inline-grid;place-items:center;width:%dpx;height:%dpx;%s">%s</span>' % (
            size + 4, size + 4, 'background:var(--butter-soft)' if rc else '',
            ('<span class="pyq-dot" style="width:%dpx;height:%dpx">%s</span>' % (size - 4, size - 4, n if n > 1 else '')) if n else '<span class="pyq-dot pyq-empty"></span>'))
    return '<span style="display:inline-flex">%s</span>' % ''.join(out)


def strip_dense(ctx):
    return len(ctx['year_cols']) > 22


def strip_head(ctx, size=22):
    if strip_dense(ctx):  # many sessions: year on top, S for supplementary underneath
        lab = lambda k: '%s<br>%s' % (k[2:4], 'S' if k.endswith('S') else '&nbsp;')
        return '<span style="display:inline-flex">%s</span>' % ''.join('<span style="display:inline-grid;place-items:center;text-align:center;width:%dpx;font:600 12px/14px var(--font-mono);color:var(--ink-soft)">%s</span>' % (size + 4, lab(k)) for k in ctx['year_cols'])
    return '<span style="display:inline-flex">%s</span>' % ''.join('<span style="display:inline-grid;place-items:center;width:%dpx;font:600 12px/1 var(--font-mono);color:var(--ink-soft)">%s</span>' % (size + 4, year_head(k)[1:]) for k in ctx['year_cols'])


def strip_table(ctx, keys, title, since=None):
    ts = ctx['topic_stats']; rows = []
    sz, wn, wq = (14, 160, 214) if strip_dense(ctx) else (16, 180, 236)
    for k in keys:
        s, t = ctx['top_by_key'][k]; x = ts[k]
        leads = [i for i in x['leads'] if since is None or any(y >= since for y in ctx['entry_of'][i].years)]
        rows.append('<tr class="%s"><td class="pyq-name" style="background:var(--cb-soft)">%s</td><td>%s</td><td class="pyq-tot">%d</td><td class="pyq-last">%s</td><td style="text-align:left">%s</td></tr>' % (
            colour_cls(s), E(t['short']), strip(ctx, k, sz), x['asks'], ("’%02d" % (x['last'] % 100)) if x['last'] else '–', '<div class="pyq-qs" style="max-width:none">%s</div>' % ''.join(badge(i, 'pyq-sm') for i in leads)))
    return ('<p class="cb-label">%s</p><table class="pyq-tt" style="table-layout:fixed"><thead><tr><th style="text-align:left;padding-left:10px;width:%dpx">TOPIC</th><th>%s</th><th style="width:58px">ASKED</th><th style="width:52px">LAST</th><th style="text-align:left;width:%dpx">QUESTIONS</th></tr></thead><tbody>%s</tbody></table>' % (
        title, wn, strip_head(ctx, sz), wq, ''.join(rows))).replace('<th><span style="display:inline-flex">', '<th style="width:%dpx"><span style="display:inline-flex">' % ((sz + 4) * len(ctx['year_cols']) + 14), 1)


def b_due(ctx):
    ts = ctx['topic_stats']; cur = ctx['cur']
    due = [k for k in ranked_topics(ctx) if overdue(ctx, k)]
    hot_from = cur.get('hot_from', STATE['recent_from'])
    hot = [k for k in ranked_topics(ctx) if any(y >= hot_from for y in ts[k]['years'])]
    gaps = []
    for k, x in ts.items():
        ys = x['years']
        for a, b in zip(ys, ys[1:]):
            if b - a >= 4 and b >= cur['overdue_before']: gaps.append((b - a, k, a, b))
    gaps.sort(key=lambda g: (-g[0], -g[3]))
    seen, glist = set(), []
    for g in gaps:
        if g[1] in seen: continue
        seen.add(g[1]); glist.append(g)
    gcols = '1fr' if strip_dense(ctx) else '1fr auto'
    gl = ''.join('<div style="display:grid;grid-template-columns:' + gcols + ';gap:6px 10px;align-items:center;justify-items:start"><span class="pyq-topic %s">%s</span><span style="font:700 15px/1 var(--font-mono)">%d → %d <span style="color:var(--ink-soft)">· %d YEARS</span></span></div>' % (
        colour_cls(ctx['top_by_key'][k][0]), E(ctx['top_by_key'][k][1]['short']), a, b, n) for n, k, a, b in glist[:6])
    only_sup = [k for k in ranked_topics(ctx) if ts[k]['asks'] and not ts[k]['dated']]
    os_ = ''.join('<span class="pyq-topic %s">%s</span>' % (colour_cls(ctx['top_by_key'][k][0]), E(ctx['top_by_key'][k][1]['short'])) for k in only_sup)
    cl, cr = ('cb-col-9', 'cb-col-3') if strip_dense(ctx) else ('cb-col-8', 'cb-col-4')
    body = ('<section class="' + cl + '" style="display:grid;gap:10px;align-content:start">%s<div style="height:6px"></div>%s</section>' % (
                strip_table(ctx, due, 'GONE QUIET · CAME AT LEAST TWICE IN DATED PAPERS, NONE SINCE %d' % (cur['overdue_before'] - 1)) if due else
                '<p class="cb-small" style="font:600 15px/1.4 var(--font-mono);letter-spacing:.06em;margin:0">GONE QUIET · NONE: EVERY TOPIC THAT CAME TWICE IN DATED PAPERS HAS COME AGAIN SINCE %d.</p>' % cur['overdue_before'],
                strip_table(ctx, hot, 'HOT NOW · ASKED IN %d OR LATER · QUESTIONS = THE ONES ASKED THEN' % hot_from, hot_from)) +
            '<section class="' + cr + '" style="display:grid;gap:16px;align-content:start"><div class="pyq-panel" style="background:var(--white)"><h3>Topics do come back</h3><p>These came back after a long gap:</p>%s</div>' % gl +
            ('<div class="pyq-panel" style="background:var(--white)"><h3>Only in supplementary papers</h3><p>Never in a dated paper so far.</p><div class="cb-tagrow">%s</div></div>' % os_ if only_sup else '') +
            '<div class="pyq-panel" style="background:var(--butter-soft)"><p>These are patterns in past papers, not predictions. Use them to decide what to revise first.</p></div></section>')
    secs = sorted({id(ctx['top_by_key'][k][0]): ctx['top_by_key'][k][0] for k in due + hot}.values(), key=lambda s: ctx['sections'].index(s))
    return board('GONE QUIET · HOT NOW', 'analysis', 'Gone quiet, and hot right now', 'Yellow columns = %d on.' % STATE['recent_from'], body, legend(secs, extra=False))


# ============================================================ differences: every "X vs Y"
def any_badge(ctx, qid, small=True):
    cls = ('pyq-sm ' if small else '') + ('' if qid in ctx['topic_of'] else 'pyq-out')
    return badge(qid, cls)


def b_differences(ctx):
    bank = ctx['bank']; tiles = []
    difs = []
    for d in ctx['cur']['differences']:
        ses = [s for i in d['ids'] for s in bank.q[i]['sessions']]
        here = [i for i in d['ids'] if i in ctx['topic_of']]
        s = ctx['topic_of'][here[0]][0]
        last = max([x['year'] for x in ses if x['year']] or [0])
        difs.append((len(ses), last, d, s))
    difs.sort(key=lambda x: (-x[0], -x[1]))
    # at most 24 small cards a board; past 24, the 8 least-asked go on a last board of big cards
    if len(difs) <= 24: chunks = [difs]
    elif len(difs) <= 32: chunks = [difs[:-8], difs[-8:]]
    else: chunks = [difs[k:k + 24] for k in range(0, len(difs), 24)]
    return [dif_board(ctx, c, k + 1, len(chunks)) for k, c in enumerate(chunks)]


def dif_board(ctx, difs, k, nk):
    bank = ctx['bank']; tiles = []
    few = len(difs) <= 8   # few differences: bigger cards that also show every version in its own words
    part = lambda d, i: ('<span class="pyq-ref" style="margin-right:4px">part %s</span>' % d['parts'][i]) if i in d['parts'] else ''
    for n, last, d, s in difs:
        if few:
            vers = ''.join('<div class="pyq-v"><span class="pyq-v-tag">%s%s%s</span><p>%s</p></div>' % (
                any_badge(ctx, i), part(d, i), ''.join(year_chip(x) for x in bank.q[i]['sessions']), q_text(bank.q[i])) for i in d['ids'])
            tiles.append('<article class="pyq-dif pyq-dif-big %s">%s<h4>%s <span>VS</span> %s</h4><div class="pyq-dif-vers">%s</div></article>' % (
                colour_cls(s), asked(n, ''), E(d['a']), E(d['b']), vers))
            continue
        ids = ''.join(any_badge(ctx, i) + part(d, i) for i in d['ids'])
        tiles.append('<article class="pyq-dif %s">%s<h4>%s <span>VS</span> %s</h4><div class="pyq-dif-ids">%s</div></article>' % (
            colour_cls(s), asked(n, ''), E(d['a']), E(d['b']), ids))
    body = '<div style="grid-column:1/-1;display:grid;grid-template-columns:repeat(%d,minmax(0,1fr));gap:14px%s">%s</div>' % (2 if few else 4, ';align-content:start' if few else '', ''.join(tiles))
    secs = sorted({id(x[3]): x[3] for x in difs}.values(), key=lambda s: ctx['sections'].index(s))
    title = 'Every “difference between” question' + ((' <span class="pyq-range">%d OF %d</span>' % (k, nk)) if nk > 1 else '')
    return board('DIFFERENCES', 'analysis', title, 'Most-asked first. Outlined IDs come from another chapter.' + (' The least asked, each with every version in its own words.' if nk > 1 and few else ''), body, legend(secs, extra=False))


# ============================================================ links between questions
def step_html(ctx, st):
    ids = ''.join(any_badge(ctx, i) for i in st['ids'])
    return '<div class="pyq-step"><div class="pyq-step-ids">%s</div><p>%s</p></div>' % (ids, E(st['label']))


def fam_html(ctx, f):
    rows = []
    joins = f.get('joins', [])
    for ri, r in enumerate(f['rows']):
        j = joins[ri - 1] if ri and ri - 1 < len(joins) else 'then'
        parts = (['<span class="pyq-to">→</span>'] if j == 'then' else ['<span class="pyq-new" style="background:var(--white);margin-right:8px;align-self:center">AND</span>']) if ri else []
        for k, st in enumerate(r):
            if k: parts.append('<span class="pyq-to">→</span>')
            parts.append(step_html(ctx, st))
        rows.append('<div class="pyq-flow">%s</div>' % ''.join(parts))
    cls = 'cb-plain pyq-grey' if f['colour'] == 'grey' else 'cb-' + f['colour']
    return '<article class="pyq-fam %s"><div class="pyq-fam-h"><h3>%s</h3><p>%s</p></div>%s</article>' % (cls, E(f['title']), E(f['why']), ''.join(rows))


def b_links(ctx, fams, part, parts):
    body = '<section class="cb-col-12" style="display:grid;gap:14px;align-content:start">%s</section>' % ''.join(fam_html(ctx, f) for f in fams)
    cols = []
    for f in fams:
        if f['colour'] not in cols: cols.append(f['colour'])
    keys = ''.join('<span class="cb-key %s">%s</span>' % ('cb-plain pyq-grey' if c == 'grey' else 'cb-' + c, E(next(s['short'] for s in ctx['sections'] if s['colour'] == c).upper())) for c in cols if any(s['colour'] == c for s in ctx['sections']))
    return board('LINKS BETWEEN QUESTIONS', 'analysis', 'Prepare once, answer many <span class="pyq-range">%d OF %d</span>' % (part, parts),
                 'Follow the arrows: each step builds on the one before.', body,
                 '<div class="cb-legend">%s<span>Outlined IDs come from another chapter of your PDF.</span></div>' % keys)


def cc_html(c):
    return '<div class="pyq-cc"><div style="display:flex;gap:5px;flex-wrap:wrap">%s</div><p>%s</p></div>' % (''.join(badge(i, 'pyq-sm') for i in c['ids']), E(c['why']))


def b_bridges(ctx):
    """bridges to other chapters, and look-alike questions kept apart; returns a list of boards"""
    bank = ctx['bank']; bridges = ctx['cur'].get('bridges', [])
    cc = [c for c in bank.merges['close_calls'] if all(i.rsplit('-', 1)[0] in ctx['codes'] for i in c['ids'])]
    rows = ''.join('<tr><td style="white-space:nowrap">%s</td><td class="pyq-arw">→</td><td style="white-space:nowrap">%s</td><td style="text-align:left">%s</td></tr>' % (
        ' '.join(any_badge(ctx, i) for i in b['here']), ' '.join(any_badge(ctx, i) for i in b['there']), E(b['note'])) for b in bridges)
    tbl = '<table class="pyq-ot"><thead><tr><th>HERE</th><th></th><th>THERE</th><th style="text-align:left">THE LINK</th></tr></thead><tbody>%s</tbody></table>' % rows
    foot = '<div class="cb-legend"><span>Dark IDs = this block · outlined IDs = another chapter of your PDF.</span></div>'
    cc_head = '<h3>Look alike, answer differently</h3><p>Kept as separate questions: each needs its own answer.</p>'
    out = []
    if bridges and len(cc) <= 9:
        body = ('<section class="cb-col-8" style="display:grid;gap:10px;align-content:start"><p class="cb-label">THE SAME IDEA IN ANOTHER CHAPTER</p>%s</section>' % tbl +
                '<section class="cb-col-4" style="display:grid;gap:10px;align-content:start"><div class="pyq-panel" style="background:var(--white)">%s%s</div></section>' % (cc_head, ''.join(cc_html(c) for c in cc)))
        return [board('LINKS BETWEEN QUESTIONS', 'analysis', 'Bridges to other chapters', 'Study these pairs together.', body, foot)]
    if bridges:
        body = '<section class="cb-col-12" style="display:grid;gap:10px;align-content:start"><p class="cb-label">THE SAME IDEA IN ANOTHER CHAPTER</p>%s</section>' % tbl
        out.append(board('LINKS BETWEEN QUESTIONS', 'analysis', 'Bridges to other chapters', 'Study these pairs together.', body, foot))
    PER = 24
    chunks = [cc[i:i + PER] for i in range(0, len(cc), PER)]
    for n, ch in enumerate(chunks, 1):
        per = (len(ch) + 2) // 3
        cols = [ch[k * per:(k + 1) * per] for k in range(3)]
        body = ('<section class="cb-col-12"><div class="pyq-panel pyq-ccbig" style="background:var(--white)"><p>Kept as separate questions: each needs its own answer.</p>'
                '<div style="display:grid;grid-template-columns:repeat(3,minmax(0,1fr));column-gap:28px">%s</div></div></section>' % (
            ''.join('<div>%s</div>' % ''.join(cc_html(c) for c in col) for col in cols)))
        out.append(board('LINKS BETWEEN QUESTIONS', 'analysis', 'Look alike, answer differently%s' % ((' <span class="pyq-range">%d OF %d</span>' % (n, len(chunks))) if len(chunks) > 1 else ''),
                         'Similar wording, different questions.', body, foot))
    return out


# ============================================================ added questions (not from the papers)
def b_missing(ctx):
    cards = []
    for n, m in enumerate(ctx['cur']['missing'], 1):
        s = ctx['sec_by_key'][m['section']]
        cards.append('<article class="pyq-addq %s"><div class="pyq-q-top"><span class="pyq-id pyq-add"><b>ADDED %d</b></span><span class="pyq-stamp">NOT FROM YOUR PAPERS</span><span class="pyq-topic %s">%s</span></div>'
                     '<p class="pyq-stem">%s</p><p class="why"><b>Why it is here:</b> %s</p></article>' % (colour_cls(s), n, colour_cls(s), E(s['short']), E(m['q']), E(m['why'])))
    half = (len(cards) + 1) // 2
    tight = sum(len(m['q']) + len(m['why']) for m in ctx['cur']['missing']) > 1350   # long texts: smaller stem and padding
    body = '<div class="pyq-cols%s" style="--pyq-n:2"><div class="pyq-col" style="gap:%dpx">%s</div><div class="pyq-col" style="gap:%dpx">%s</div></div>' % (
        ' pyq-tight' if tight else '', 10 if tight else 14, ''.join(cards[:half]), 10 if tight else 14, ''.join(cards[half:]))
    secs = sorted({m['section']: ctx['sec_by_key'][m['section']] for m in ctx['cur']['missing']}.values(), key=lambda s: ctx['sections'].index(s))
    return board('ADDED · NOT YET ASKED', 'analysis', 'Important, but never asked', 'Added by me, not from your PDF: standard topics your papers have not covered yet.', body,
                 legend(secs, extra=False) + '<span class="pyq-foot"><span class="pyq-stamp">ADDED</span> DASHED CARD = NOT A PREVIOUS-YEAR QUESTION</span>')


# ============================================================ last night: top topics
def top_card(ctx, rank, key):
    bank = ctx['bank']; s, t = ctx['top_by_key'][key]; x = ctx['topic_stats'][key]
    lead, also = ctx['cur']['top'].get('flagship', {}).get(key, [x['leads'][0], x['leads'][1:3]])
    e = ctx['entry_of'][lead]; q = bank.q[e.lead]
    stem = E(q['stem']) + ((' <span class="pyq-hint">%s</span>' % E(q['hint'])) if q['hint'] else '')
    subs = ('<p class="pyq-top-subs">%s</p>' % ' '.join('<span class="pyq-l">%s)</span>%s' % ('abcdefgh'[k], E(v)) for k, v in enumerate(q['subs']))) if q['subs'] else ''
    also_ids = []
    for a in also:
        l = ctx['entry_of'][a].lead
        if l != e.lead and l not in also_ids: also_ids.append(l)
    dated = sorted({sv['label'] for i in x['ids'] for sv in bank.q[i]['sessions'] if sv['year']})
    came = ' · '.join(dated + (['SUPPLE ×%d' % x['supple']] if x['supple'] else []) + (['NO YEAR ×%d' % x['noyear']] if x['noyear'] else []))
    chip = '<span class="pyq-topic %s">%s</span>' % (colour_cls(s), E(t['short']))
    alsol = ('<div class="pyq-meta"><span class="cb-label">SAME TOPIC</span>%s</div>' % ''.join(badge(i, 'pyq-sm') for i in also_ids)) if also_ids else ''
    return ('<article class="pyq-top %s" data-key="%s"><div class="pyq-rank">%d</div><div class="pyq-top-b"><div class="pyq-q-top">%s%s%s%s<span style="margin-left:auto">%s</span></div>'
            '<p class="pyq-stem">%s</p>%s%s<p class="pyq-ref"><b>THE TOPIC CAME</b> %s</p></div></article>' % (
                colour_cls(s), key, rank, badge(e.lead), stars(e.asks), new_mark(e), chip, asked(x['asks'], 'TOPIC'), stem, subs, alsol, E(came)))


def b_last_night(ctx, cols, part, parts, extra_html=''):
    secs = []
    for col in cols:
        for k in col:
            for kk in (ctx['next_keys'] if k == '@next' else [k]):  # the "next" panel's chips are coloured too
                s = ctx['top_by_key'][kk][0]
                if s not in secs: secs.append(s)
    secs.sort(key=lambda s: ctx['sections'].index(s))
    rank = ctx['top_rank']
    body = '<div class="pyq-cols" style="--pyq-n:%d">%s</div>%s' % (len(cols), ''.join('<div class="pyq-col" style="gap:14px">%s</div>' % ''.join((next_html(ctx, ctx['next_keys']) if k == '@next' else top_card(ctx, rank[k], k)) for k in col) for col in cols), extra_html)
    return board('LAST NIGHT', 'night', 'The night before: top %d <span class="pyq-range">%d OF %d</span>' % (ctx['cur']['top']['n'], part, parts),
                 E(ctx['cur']['top']['rule']), body, legend(secs))


def next_html(ctx, keys):
    bank = ctx['bank']; items = []
    for k in keys:
        s, t = ctx['top_by_key'][k]; lead = ctx['cur']['top'].get('flagship', {}).get(k, [ctx['topic_stats'][k]['leads'][0], []])[0]
        e = ctx['entry_of'][lead]
        items.append('<div style="display:grid;grid-template-columns:auto 1fr auto;gap:10px;align-items:center;padding:6px 0;border-bottom:1px solid var(--line)">%s<span style="font:400 19px/1.25 var(--font-serif)">%s</span>%s</div>' % (
            badge(e.lead, 'pyq-sm'), E(bank.q[e.lead]['stem']), '<span class="pyq-topic %s">%s<small>%d×</small></span>' % (colour_cls(s), E(t['short']), ctx['topic_stats'][k]['asks'])))
    return '<div class="pyq-panel" style="background:var(--white)"><h3>If there is time: the next %d</h3>%s</div>' % (len(keys), ''.join(items))


# ============================================================ items: cards (with headings) that the paginator places
def item_html(ctx, it, vers=None, cont=False, more=False):
    c = card(ctx['bank'], it['e'], ctx, vers=vers, cont=cont, more=more)
    if it.get('wrap'):
        return '<div class="pyq-blk" data-ch="%s">%s%s</div>' % (it['code'], '' if cont else it['pre'], c)
    return c


def group_items(ctx, L):
    return [{'e': e, 'lead': e.lead, 'code': e.chapter, 'pre': '', 'wrap': False} for e in ctx['entries'][L]]


# ============================================================ bundles: several chapters in one PDF
BIG_CHAPTER = 12   # a chapter with at least this many questions gets its own opener; smaller neighbours share one


def ch_label(bank, code):
    t = bank.chapter[code]['title']
    return t.upper() if (' ' not in t and len(t) <= 9) else code


def ch_count(bank, code):
    return sum(len(g['ids']) for g in bank.chapter[code]['groups'])


def chapter_runs(ctx):
    """big chapters stand alone; consecutive small chapters share one opener and flow together"""
    bank = ctx['bank']; runs = []
    for code in ctx['codes']:
        big = ch_count(bank, code) >= BIG_CHAPTER
        if big or not runs or runs[-1]['big']:
            runs.append({'codes': [code], 'big': big})
        else:
            runs[-1]['codes'].append(code)
    return [r['codes'] for r in runs]


def chapter_strip(ctx, code):
    bank = ctx['bank']
    nq = ch_count(bank, code); ne = sum(len(bank.entries(code, g['letter'])) for g in bank.chapter[code]['groups'])
    return ('<div class="pyq-chh"><b>%s</b><span>%s · %d QUESTION%s · %d TO PREPARE</span></div>' % (
        E(bank.chapter[code]['title']), code, nq, '' if nq == 1 else 'S', ne))


def group_strip(code, L, ne):
    return ('<div class="pyq-gh"><span class="pyq-gl">GROUP %s</span><span class="pyq-gn">%s</span><span class="pyq-gc">%d TO PREPARE</span></div>' % (
        L, E(GROUP_NAME[L].upper()), ne))


def run_items(ctx, run):
    """the cards of a run in order; each card carries the chapter / group headings that open before it"""
    bank = ctx['bank']; out = []
    for code in run:
        first_in_chapter = True
        for g in bank.chapter[code]['groups']:
            ents = bank.entries(code, g['letter'])
            for k, e in enumerate(ents):
                pre = ''
                if first_in_chapter and len(run) > 1: pre += chapter_strip(ctx, code)
                if k == 0: pre += group_strip(code, g['letter'], len(ents))
                first_in_chapter = False
                out.append({'e': e, 'lead': e.lead, 'code': code, 'pre': pre, 'wrap': True})
    return out


def run_title(bank, codes):
    titles = [bank.chapter[c]['title'] for c in codes]
    if len(', '.join(titles)) > 34:  # optional display short name, e.g. BLD -> Blood
        titles = [bank.chapter[c].get('short') or bank.chapter[c]['title'] for c in codes]
    return ', '.join(titles) if len(', '.join(titles)) <= 34 else ', '.join(codes)


def b_run_opener(ctx, run):
    bank = ctx['bank']
    ents = [e for c in run for g in bank.chapter[c]['groups'] for e in bank.entries(c, g['letter'])]
    nq = sum(len(e.ids) for e in ents)
    yrs = sorted({y for e in ents for y in e.years})
    sup = sum(1 for e in ents for s in e.sessions if not s['year'])
    cnt = collections.Counter(ctx['topic_of'][i][1]['key'] for e in ents for i in e.ids)
    def lab(k):
        s, t = ctx['top_by_key'][k]
        pre = ('%s · ' % t['ids'][0].rsplit('-', 1)[0]) if len(run) > 1 else ''
        return '%s%s <span style="color:var(--on-night-soft)">· %d</span>' % (pre, E(t['short']), cnt[k])
    road = [lab(k) for k, n in cnt.most_common(8)]
    titles = [bank.chapter[c]['title'].upper() for c in run]
    size = 210 if len(run) == 1 and len(titles[0]) <= 12 else (150 if len(run) == 1 else 120)
    poster = '<br>'.join(titles) if len(run) <= 3 else '<br>'.join(' · '.join(titles[i:i + 2]) for i in range(0, len(titles), 2))
    main = ('<p class="cb-cover-kicker">%s · %s</p><h1 class="cb-poster" style="font-size:%dpx">%s</h1>' % (
        'CHAPTER' if len(run) == 1 else 'CHAPTERS', ' · '.join(run), size, poster))
    span = ('dated papers %d–%d' % (yrs[0], yrs[-1])) if yrs else 'no dated paper'
    take = ('%d question%s, %d to prepare. They come from %s%s. Most asked here: the list on the right.' % (
        nq, '' if nq == 1 else 's', len(ents), span, (' and %d supplementary question%s' % (sup, '' if sup == 1 else 's')) if sup else ''))
    return night(' · '.join(ch_label(bank, c) for c in run), main, take, road, orb=(900, -200, -300))


def b_run_questions(ctx, cols, part, parts):
    """cols: list of columns, each a list of items {html, lead, code}"""
    bank = ctx['bank']
    codes, secs_here = [], []
    for col in cols:
        for it in col:
            if it['code'] not in codes: codes.append(it['code'])
            s = ctx['topic_of'][it['lead']][0]
            if s not in secs_here: secs_here.append(s)
    secs_here.sort(key=lambda s: ctx['sections'].index(s))
    title = '%s <span class="pyq-range">%d OF %d</span>' % (E(run_title(bank, codes)), part, parts)
    body = '<div class="pyq-cols" style="--pyq-n:%d">%s</div>' % (len(cols), ''.join(
        '<div class="pyq-col">%s</div>' % ''.join(it['html'] for it in col) for col in cols))
    return board('QUESTIONS · %s' % ' · '.join(ch_label(bank, c) for c in codes), codes, title, '', body, legend(secs_here))
