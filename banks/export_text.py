#!/usr/bin/env python3
"""Export each subject's PYQs to one plain-text bank in text/<subject>_pyq.md.

The banks are for Claude Projects (a GitHub-connected project, or pasted as a knowledge doc):
every question in its exact words, repeats folded under their lead, how often and when each was
asked, the topic ranking of every curated block, and a paper-by-paper index.

    python3 export_text.py                 # all subjects
    python3 export_text.py pharmacology    # one subject

The numbers come from the same code the PDFs use (boards.make_ctx), so they match the PDFs.
Nothing in build.py reads text/. Regenerate after any change to a subject's JSON.
"""
import json, os, sys, datetime, collections
import boards as B

ROOT = os.path.dirname(os.path.abspath(__file__))
SUBJECTS = ['pharmacology', 'pathology', 'microbiology']
LETTERS = 'abcdefghijklmnopqrstuvwxyz'


def load(sub):
    j = lambda *p: json.load(open(os.path.join(ROOT, sub, *p), encoding='utf-8'))
    data, merges, blocks = j('questions.json'), j('merges.json'), j('blocks.json')
    curs = []
    for b in blocks['blocks']:
        p = os.path.join(ROOT, sub, 'topics', b['key'] + '.json')
        curs.append((b, json.load(open(p, encoding='utf-8')) if os.path.exists(p) else None))
    return data, merges, blocks, curs


def sess_list(ses):
    return ' · '.join(s['label'] for s in ses) or 'no session printed'


def last_year(ses):
    ys = [s['year'] for s in ses if s['year']]
    return max(ys) if ys else None


def stars(n):
    return '★★★' if n >= 3 else ('★★' if n == 2 else '★')


def q_body(q, ref_word):
    out = [q['stem'].strip()]
    if q['hint']: out.append('(%s)' % q['hint'].strip())
    for k, s in enumerate(q['subs']):
        out.append('  (%s) %s' % (LETTERS[k], s.strip()))
    refs = []
    if q['topics']: refs.append('; '.join(q['topics']))
    for k, t in sorted(q['sub_topics'].items(), key=lambda kv: int(kv[0])):
        refs.append('(%s) %s' % (LETTERS[int(k)], '; '.join(t)))
    if refs: out.append('%s: %s' % (ref_word, ' | '.join(refs)))
    if q['fits']: out.append('Belongs with: %s' % q['fits'])
    return out


def export(sub):
    data, merges, blocks, curs = load(sub)
    bank = B.Bank(data, merges)
    B.set_groups(data)
    Q = data['questions']
    title = data['title']
    ref_word = 'Topic ref'
    today = datetime.date.today().isoformat()

    # per-block contexts (same numbers as the PDFs)
    ctxs, block_of = [], {}
    for b, cur in curs:
        if not cur: continue
        ctx = B.make_ctx(bank, blocks, cur)
        ctxs.append((b, cur, ctx))
        for c in b['chapters']: block_of[c] = (b, cur, ctx)

    def entry_of(qid):
        b, cur, ctx = block_of[Q[qid]['chapter']]
        return ctx['entry_of'][qid], ctx, cur

    all_entries = []
    for ch in data['chapters']:
        all_entries += bank.entries(ch['code'])
    n_q, n_e = len(Q), len(all_entries)
    n_a = sum(len(q['sessions']) for q in Q.values())
    dated = [s['year'] for q in Q.values() for s in q['sessions'] if s['year']]
    recent_from = curs[0][1]['recent_from'] if curs and curs[0][1] else 2022

    L = []
    w = L.append
    w('# %s PYQ BANK' % title.upper())
    w('')
    w('%s' % data.get('source', ''))
    w('Generated %s from github.com/Dr-Anmol/pyq-pdf (%s/). Do not edit by hand: change the JSON and run export_text.py.' % (today, sub))
    w('')
    w('%d questions · %d to prepare after folding reworded repeats · %d exam appearances · dated papers %d–%d plus supplementary.' % (n_q, n_e, n_a, min(dated), max(dated)))
    w('')
    w('## HOW TO READ THIS FILE')
    w('')
    w('- Every question is in the paper\'s exact words, typos included. Text in [= ...] is a typo note added during extraction.')
    w('- ID = chapter code - group letter + number in the source PDF. Example: %s.' % all_entries[0].lead)
    gnames = collections.OrderedDict()
    for ch in data['chapters']:
        for g in ch['groups']: gnames.setdefault(g['letter'], g['label'])
    w('- Groups: ' + ' · '.join('%s = %s' % (k, v) for k, v in sorted(gnames.items())) + '.')
    w('- ×N = how many times the question appeared in exams, counting every reworded version. ★★★ = 3 or more, ★★ = 2, ★ = once.')
    w('- RECENT = asked in %d or later. "2023 P1" = 2023 Paper 1. "Supple" = supplementary paper (undated if no year). "No year" = none printed.' % recent_from)
    w('- Topic = the curated topic the question belongs to, with how often that whole topic has been asked (topic ×N).')
    w('- "Same question, other wording" lists the reworded repeats folded under the lead. Each keeps its own exact words and papers.')
    w('- %s = the topic reference printed in the PYQ PDF (page numbers removed).' % ref_word)
    w('- Items marked ADDED were never asked. They were added during curation as important gaps. They are NOT previous-year questions.')
    w('- Parts: 1 Chapters at a glance · 2 Focus map by block · 3 Every question by chapter and group · 4 Paper-by-paper index.')
    w('')

    # ---------------------------------------------------------- PART 1
    w('## PART 1 — CHAPTERS AT A GLANCE')
    w('')
    w('Code | Chapter | Questions | To prepare | Appearances | Since %d | Last asked | Paper 1 / Paper 2 (dated)' % recent_from)
    for ch in data['chapters']:
        ids = [i for g in ch['groups'] for i in g['ids']]
        ses = [s for i in ids for s in Q[i]['sessions']]
        ents = bank.entries(ch['code'])
        rec = sum(1 for s in ses if s['year'] and s['year'] >= recent_from)
        p1 = sum(1 for s in ses if s['year'] and s['paper'] == 1)
        p2 = sum(1 for s in ses if s['year'] and s['paper'] == 2)
        w('%s | %s | %d | %d | %d | %d | %s | %d / %d' % (ch['code'], ch['title'], len(ids), len(ents), len(ses), rec, last_year(ses) or '–', p1, p2))
    w('')
    w('Blocks (one PYQ PDF each): ' + ' · '.join('%s = %s' % (b['key'], ' + '.join(b['chapters'])) for b in blocks['blocks']))
    w('')
    w('### Most-repeated questions in the whole subject (asked 3 or more times)')
    w('')
    rep = sorted([e for e in all_entries if e.asks >= 3], key=lambda e: (-e.asks, -(last_year(e.sessions) or 0), e.lead))
    for e in rep:
        stem = ' '.join(Q[e.lead]['stem'].split())
        if len(stem) > 110: stem = stem[:107].rstrip() + '...'
        w('- %s ×%d (last %s): %s' % (e.lead, e.asks, last_year(e.sessions) or 'undated', stem))
    if not rep: w('- none')
    w('')

    # ---------------------------------------------------------- PART 2
    w('## PART 2 — FOCUS MAP BY BLOCK')
    w('')
    w('Topics are ranked by how often they were asked, then by the most recent year. TOP = in the block\'s night-before top list. HOT = asked in the hot-now years. DUE = asked at least twice in dated papers but gone quiet (worth revising: it may return).')
    w('')
    for bi, (b, cur, ctx) in enumerate(ctxs, 1):
        ts = ctx['topic_stats']; st = ctx['stats']
        rank = B.ranked_topics(ctx)
        ntop = cur['top'].get('n', 15)
        w('### Block %d — %s (%s)' % (bi, cur['title'], ' + '.join(b['chapters'])))
        w('')
        w('%d questions · %d to prepare · %d appearances · RECENT from %d · HOT from %d · DUE if not asked since %d' % (
            st['n_total'], st['n_entries'], st['n_asks'], cur['recent_from'], cur['hot_from'], cur['overdue_before']))
        w('')
        w('Areas in study order: ' + ' → '.join('%d %s' % (s['n'], s['title']) for s in cur['sections']))
        w('')
        w('Topic ranking:')
        for r, k in enumerate(rank, 1):
            s, t = ctx['top_by_key'][k]; x = ts[k]
            tags = []
            if r <= ntop: tags.append('TOP')
            if x['last'] and x['last'] >= cur['hot_from']: tags.append('HOT')
            if B.overdue(ctx, k): tags.append('DUE')
            w('%d. %s — ×%d · last %s%s · area: %s · questions: %s' % (
                r, t['title'], x['asks'], x['last'] or 'undated', (' · ' + ' '.join(tags)) if tags else '', s['short'], ', '.join(x['leads'])))
        w('')
        if cur.get('insights'):
            w('Patterns in this block:')
            for ins in cur['insights']:
                try: txt = B.fill(ins['t'], st)
                except (KeyError, IndexError, ValueError): txt = ins['t']
                w('- %s: %s' % (ins['h'], txt))
            w('')
        if cur.get('differences'):
            w('Difference (X vs Y) questions:')
            for d in cur['differences']:
                w('- %s vs %s — %s' % (d['a'], d['b'], ', '.join(d['ids'])))
            w('')
        if cur.get('bridges'):
            w('Links to other chapters:')
            for br in cur['bridges']:
                w('- %s ↔ %s — %s' % (', '.join(br['here']), ', '.join(br['there']), br['note']))
            w('')
        if cur.get('missing'):
            w('ADDED — important but never asked (NOT previous-year questions):')
            for m in cur['missing']:
                w('- ADDED: %s (%s)' % (m['q'], m['why']))
            w('')

    # ---------------------------------------------------------- PART 3
    w('## PART 3 — EVERY QUESTION, BY CHAPTER AND GROUP')
    w('')
    for ch in data['chapters']:
        ids = [i for g in ch['groups'] for i in g['ids']]
        ses = [s for i in ids for s in Q[i]['sessions']]
        w('### %s — %s' % (ch['code'], ch['title']))
        w('')
        w('%d questions · %d to prepare · %d appearances · last asked %s' % (len(ids), len(bank.entries(ch['code'])), len(ses), last_year(ses) or '–'))
        w('')
        for g in ch['groups']:
            ents = bank.entries(ch['code'], g['letter'])
            w('#### %s Group %s — %s (%d questions, %d to prepare)' % (ch['code'], g['letter'], g['label'], len(g['ids']), len(ents)))
            w('')
            for e in ents:
                q = Q[e.lead]
                _, ctx, cur = entry_of(e.lead)
                s, t = ctx['topic_of'][e.lead]
                head = ['**%s**' % e.lead, '%s ×%d' % (stars(e.asks), e.asks)]
                if any(y >= cur['recent_from'] for y in e.years): head.append('RECENT')
                head.append('Topic: %s (topic ×%d)' % (t['short'], ctx['topic_stats'][t['key']]['asks']))
                if q['marks']: head.append('Marks: %s' % q['marks'])
                w(' · '.join(head))
                for line in q_body(q, ref_word): w(line)
                w('Asked: %s' % sess_list(q['sessions']))
                others = e.ids[1:]
                if others:
                    w('Same question, other wording:')
                    for o in others:
                        oq = Q[o]
                        body = q_body(oq, ref_word)
                        w('- %s (%s)%s: %s' % (o, sess_list(oq['sessions']), (' · Marks: %s' % oq['marks']) if oq['marks'] else '', body[0]))
                        for line in body[1:]: w('  ' + line)
                w('')

    # ---------------------------------------------------------- PART 4
    w('## PART 4 — PAPER-BY-PAPER INDEX')
    w('')
    w('Which question IDs appeared in each paper, newest first. Look the IDs up in Part 3.')
    w('')
    by = collections.OrderedDict()
    for qid, q in Q.items():
        for s in q['sessions']:
            by.setdefault(s['label'], []).append(qid)
    order = lambda lab: (-(int(lab[:4]) if lab[:4].isdigit() else 0), lab)
    chap_order = {c['code']: n for n, c in enumerate(data['chapters'])}
    for lab in sorted(by, key=order):
        ids = sorted(set(by[lab]), key=lambda i: (chap_order[Q[i]['chapter']], Q[i]['group'], Q[i]['num']))
        w('- %s (%d): %s' % (lab, len(ids), ', '.join(ids)))
    w('')
    w('END OF %s PYQ BANK' % title.upper())

    os.makedirs(os.path.join(ROOT, 'text'), exist_ok=True)
    path = os.path.join(ROOT, 'text', '%s_pyq.md' % sub)
    open(path, 'w', encoding='utf-8').write('\n'.join(L) + '\n')

    # self-check: every ID once in Part 3, appearances unchanged
    txt = '\n'.join(L)
    part3 = txt.split('## PART 3')[1].split('## PART 4')[0]
    missing = [i for i in Q if ('**%s**' % i) not in part3 and ('- %s (' % i) not in part3]
    assert not missing, ('IDs missing from Part 3', missing[:10])
    assert sum(e.asks for e in all_entries) == n_a, 'appearance count changed'
    print('%s: %d questions, %d to prepare, %d appearances -> %s (%d KB)' % (sub, n_q, n_e, n_a, os.path.relpath(path, ROOT), os.path.getsize(path) // 1024))


if __name__ == '__main__':
    for s in (sys.argv[1:] or SUBJECTS):
        export(s)
