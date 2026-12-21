#!/usr/bin/env python3
"""Small SVG chart maker in the house style (docs/FORMAT.md "Chart style").

Used from a short Python script:
    import sys; sys.path.insert(0, 'tools'); from chartkit import flow, tree, pairs, save
    save('case-digoxin-aki', flow('cd', 'Title', [('Head', ['line', 'line'], 'r'), ...], note='...', per_row=3))

Colours: g therapeutic green · r toxic coral · b blue · a amber caution · p purple · n grey.
Every chart takes a short id prefix used for its marker id: keep it unique across the PDF.
"""
import os
from html import escape as esc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
COL = dict(g=('#2F7D66', '#e6f2ec'), r=('#B5523B', '#fbe6df'), b=('#1f5f8b', '#eef3f7'),
           a=('#8A6A1F', '#fbf3e2'), p=('#6b4c8a', '#f1ecf6'), n=('#555', '#f3f3f3'))
HEAD, BODY, LH = 10.5, 9.4, 13


def _marker(mid):
    return (f'<defs><marker id="{mid}" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto">'
            f'<path d="M0,0L8,4L0,8z" fill="#555"/></marker></defs>')


def _box(x, y, w, h, head, lines, c, align='middle'):
    stroke, fill = COL[c]
    tx = x + w / 2 if align == 'middle' else x + 8
    out = [f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" rx="6" fill="{fill}" stroke="{stroke}"/>']
    ty = y + 17
    if head:
        out.append(f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="{"middle" if align == "middle" else "start"}" '
                   f'font-size="{HEAD}" font-weight="650" fill="{stroke}">{esc(head)}</text>')
        ty += 15
    for ln in lines:
        out.append(f'<text x="{tx:.1f}" y="{ty:.1f}" text-anchor="{"middle" if align == "middle" else "start"}" '
                   f'font-size="{BODY}" fill="#333">{esc(ln)}</text>')
        ty += LH
    return ''.join(out)


def _box_h(head, lines):
    return 17 + (15 if head else 0) + LH * len(lines) - 4


def _title(W, t):
    return f'<text x="{W/2:.0f}" y="16" text-anchor="middle" font-size="13" font-weight="650">{esc(t)}</text>'


def _note(W, y, note):
    out = []
    for i, ln in enumerate(note if isinstance(note, list) else [note]):
        out.append(f'<text x="{W/2:.0f}" y="{y + i*13:.0f}" text-anchor="middle" font-size="10" fill="#333">{esc(ln)}</text>')
    return ''.join(out)


def flow(mid, title, steps, note=None, per_row=4, W=560, gap=14):
    """Boxes joined by arrows, left to right, wrapping into rows of per_row (snake down at the row end)."""
    rows = [steps[i:i + per_row] for i in range(0, len(steps), per_row)]
    bw = (W - 20 - gap * (per_row - 1)) / per_row
    out, y = [_marker(mid), _title(W, title)], 30
    prev = None
    for r, row in enumerate(rows):
        h = max(_box_h(s[0], s[1]) for s in row) + 6
        for i, (head, lines, c) in enumerate(row):
            x = 10 + i * (bw + gap)
            out.append(_box(x, y, bw, h, head, lines, c))
            if i > 0:
                out.append(f'<path d="M{x - gap + 1:.1f},{y + h/2:.1f} L{x - 2:.1f},{y + h/2:.1f}" stroke="#555" marker-end="url(#{mid})"/>')
        if prev is not None:  # from bottom of last box of previous row to top of first box of this row
            px, py = prev
            fx = 10 + bw / 2
            mid_y = y - 9
            out.append(f'<path d="M{px:.1f},{py:.1f} L{px:.1f},{mid_y:.1f} L{fx:.1f},{mid_y:.1f} L{fx:.1f},{y - 2:.1f}" '
                       f'fill="none" stroke="#555" marker-end="url(#{mid})"/>')
        prev = (10 + (len(row) - 1) * (bw + gap) + bw / 2, y + h)
        y += h + 22
    if note:
        out.append(_note(W, y + 2, note)); y += 13 * (len(note) if isinstance(note, list) else 1)
    return f'<svg viewBox="0 0 {W} {y + 6:.0f}" xmlns="http://www.w3.org/2000/svg">' + ''.join(out) + '</svg>'


def tree(mid, title, root, branches, note=None, W=560, gap=10):
    """root = (head, lines, colour); branches = list of (head, lines, colour) side by side under it."""
    n = len(branches)
    rh = _box_h(root[0], root[1]) + 6
    rw = min(W - 40, 260)
    out = [_marker(mid), _title(W, title), _box((W - rw) / 2, 28, rw, rh, *root)]
    bw = (W - 20 - gap * (n - 1)) / n
    by = 28 + rh + 30
    bh = max(_box_h(b[0], b[1]) for b in branches) + 6
    bus = 28 + rh + 14
    out.append(f'<path d="M{W/2:.1f},{28 + rh:.1f} L{W/2:.1f},{bus:.1f}" stroke="#555"/>')
    xs = [10 + i * (bw + gap) + bw / 2 for i in range(n)]
    out.append(f'<path d="M{xs[0]:.1f},{bus:.1f} L{xs[-1]:.1f},{bus:.1f}" stroke="#555"/>')
    for i, b in enumerate(branches):
        out.append(f'<path d="M{xs[i]:.1f},{bus:.1f} L{xs[i]:.1f},{by - 2:.1f}" stroke="#555" marker-end="url(#{mid})"/>')
        out.append(_box(10 + i * (bw + gap), by, bw, bh, *b))
    y = by + bh + 18
    if note:
        out.append(_note(W, y, note)); y += 13 * (len(note) if isinstance(note, list) else 1)
    return f'<svg viewBox="0 0 {W} {y:.0f}" xmlns="http://www.w3.org/2000/svg">' + ''.join(out) + '</svg>'


def pairs(mid, title, rows, left_label=None, right_label=None, note=None, W=560, lw=0.46):
    """Problem → fix rows. rows = list of ((head, lines, colour), (head, lines, colour))."""
    out = [_marker(mid), _title(W, title)]
    y = 28
    L = (W - 20) * lw; R = W - 20 - L - 40
    if left_label or right_label:
        out.append(f'<text x="{10 + L/2:.0f}" y="{y + 8}" text-anchor="middle" font-size="10" font-weight="650" fill="#555">{esc(left_label or "")}</text>')
        out.append(f'<text x="{W - 10 - R/2:.0f}" y="{y + 8}" text-anchor="middle" font-size="10" font-weight="650" fill="#555">{esc(right_label or "")}</text>')
        y += 16
    for a, b in rows:
        h = max(_box_h(*a[:2]), _box_h(*b[:2])) + 6
        out.append(_box(10, y, L, h, *a))
        out.append(f'<path d="M{10 + L + 4:.1f},{y + h/2:.1f} L{W - 10 - R - 4:.1f},{y + h/2:.1f}" stroke="#555" stroke-width="1.4" marker-end="url(#{mid})"/>')
        out.append(_box(W - 10 - R, y, R, h, *b))
        y += h + 8
    if note:
        out.append(_note(W, y + 10, note)); y += 10 + 13 * (len(note) if isinstance(note, list) else 1)
    return f'<svg viewBox="0 0 {W} {y + 4:.0f}" xmlns="http://www.w3.org/2000/svg">' + ''.join(out) + '</svg>'


def save(name, svg):
    p = os.path.join(ROOT, 'snippets', 'svg', name + '.svg')
    if os.path.exists(p):
        raise SystemExit(f'{name}.svg already exists: pick another name')
    open(p, 'w').write(svg + '\n')
    return p
