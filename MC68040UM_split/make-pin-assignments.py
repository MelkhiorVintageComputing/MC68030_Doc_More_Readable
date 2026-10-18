#!/usr/bin/env python3
"""Write pin-assignments.csv, pin-assignment-packages.csv and pin-assignments.md.

Section 12.2 of MC68040UM.pdf draws the pin assignment of every package: four
pin grid arrays (PDF pages 352-355, printed 12-2 to 12-5) and three 184-pin
quad flat packs (356-358, printed 12-6 to 12-8). Unlike the MC68000 manual's
scanned drawings these have a real text layer, so the pins are read from it
rather than by eye:

  * a grid array's labels sit under their pin circles, between the row
    letters printed down the left (T at the top to A, no I or O) and the
    column numbers printed along the bottom (1 to 18). Each label goes to the
    row whose letter is level with its circle and the column whose number is
    under its centre, and no cell may be claimed twice;
  * a quad flat pack's labels are set horizontally down the left and right
    sides and turned through 90 degrees along the top and bottom. Pin 1 is
    the first on the bottom edge at the left, and the count runs
    anticlockwise, 46 pins a side. Each drawing prints the numbers of the
    pins at its corners and at a few points along each side, and every one
    must fall on the pin the count gives it.

Active-low signals are marked in the drawings by an overbar, which is drawn
as a line rather than set as text. A label counts as overbarred when a
short line runs along its top edge - horizontal over a horizontal label,
vertical beside a turned one.

The drawings are then checked against three things the manual says
elsewhere, each of which would expose a misread pin: the boundary-scan
description of Section 6, whose pin map places every MC68040 signal and
classifies every power pin; the power-pin tables printed under six of the
seven drawings; and the differences between the parts as Sections 1 and
Appendices A to C describe them. Every disagreement is either listed below
as a known source fault, with the reason, or stops the script.
"""
import collections
import csv
import html
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), 'MC68040UM.pdf')

ROWS = 'TSRQPNMLKJHGFEDCBA'

# (column, parts, package, paragraph, printed page, PDF page, kind)
PACKAGES = [
    ('pga_mc68040',    'MC68040',    '179-pin PGA (RC)', '12.2.1', '12-2', 352, 'pga'),
    ('pga_mc68lc040',  'MC68LC040',  '179-pin PGA (RC)', '12.2.2', '12-3', 353, 'pga'),
    ('pga_mc68ec040',  'MC68EC040',  '179-pin PGA (RC)', '12.2.3', '12-4', 354, 'pga'),
    ('pga_mc68040v',   'MC68040V',   '182-pin PGA (RC)', '12.2.4', '12-5', 355, 'pga'),
    ('pga_mc68ec040v', 'MC68EC040V', '182-pin PGA (RC)', '12.2.4', '12-5', 355, 'pga'),
    ('qfp_mc68lc040',  'MC68LC040',  '184-pin QFP (FE)', '12.2.5', '12-6', 356, 'qfp'),
    ('qfp_mc68ec040',  'MC68EC040',  '184-pin QFP (FE)', '12.2.6', '12-7', 357, 'qfp'),
    ('qfp_mc68040v',   'MC68040V',   '184-pin QFP (FE)', '12.2.7', '12-8', 358, 'qfp'),
    ('qfp_mc68ec040v', 'MC68EC040V', '184-pin QFP (FE)', '12.2.7', '12-8', 358, 'qfp'),
]

# The MC68040V and MC68EC040V share a drawing, which marks one pin with an
# asterisk and says under it "On MC68EC040V this pin is called JS1". The
# MC68EC040V columns are that drawing with that one pin renamed.
SHARED_NOTE = 'On MC68EC040V this pin is called JS1.'

# Spellings in the drawings that name the same thing as another spelling.
# The quad flat packs print the test data output TD0, with a zero, where
# every other mention in the manual - the grid arrays, Table 5-1, Section 6
# and its boundary-scan description - has the letter O. The MC68040V grid
# array prints one unconnected pin N/C and another NC.
SPELLING = {'TD0': 'TDO', 'N/C': 'NC'}

# Rows, in the order of the manual's signal index (Table 5-1), with the
# parts' own signals after the ones they replace.
SIGNALS = (
    ['A%d' % i for i in range(32)] + ['D%d' % i for i in range(32)] +
    ['TT0', 'TT1', 'TM0', 'TM1', 'TM2', 'TLN0', 'TLN1', 'UPA0', 'UPA1',
     'R/W', 'SIZ0', 'SIZ1', 'LOCK', 'LOCKE', 'CIOUT',
     'TS', 'TIP', 'TA', 'TEA', 'TCI', 'TBI',
     'DLE', 'JS0', 'SC0', 'SC1', 'MI', 'BR', 'BG', 'BB',
     'CDIS', 'MDIS', 'JS1', 'RSTI', 'RSTO',
     'IPL0', 'IPL1', 'IPL2', 'IPEND', 'AVEC',
     'PST0', 'PST1', 'PST2', 'PST3', 'BCLK', 'PCLK', 'JS2',
     'SCD', 'LOC', 'LFO',
     'TCK', 'TMS', 'TDI', 'TDO', 'TRST',
     'VCC', 'GND', 'NC'])
POWER = ('VCC', 'GND', 'NC')

# ---------------------------------------------------- known source faults ----
# Pins a power-pin table lists that its drawing gives to a signal. The
# addendum of June 1998 reports the grid-array ones, naming pages 12-2, 12-3
# and 12-5; 12-5 is in fact correct and 12-4 is not. It does not mention the
# quad flat packs, whose tables make the same mistake with the same pin.
TABLE_FAULTS = {
    352: {'S6'}, 353: {'S6'}, 354: {'S6'},
    356: {'10'}, 357: {'10'},
}

# How each part's drawing differs from the one it is described against, as
# (pin, from, to). Sections 1 and the appendices describe all but the last
# group of the MC68040V quad flat pack's - see the README.
PGA_CHANGES = {
    ('pga_mc68040', 'pga_mc68lc040'): {('T9', 'DLE', 'JS0')},
    ('pga_mc68lc040', 'pga_mc68ec040'): {('S6', 'MDIS', 'JS1')},
    ('pga_mc68lc040', 'pga_mc68040v'): {
        ('T3', 'TRST', 'NC'), ('T9', 'JS0', 'NC'), ('R9', 'PCLK', 'JS2'),
        ('D4', None, 'LFO'), ('K4', None, 'LOC'), ('M4', None, 'SCD')},
    ('pga_mc68040v', 'pga_mc68ec040v'): {('S6', 'MDIS', 'JS1')},
}
QFP_CHANGES = {
    ('qfp_mc68lc040', 'qfp_mc68ec040'): {('10', 'MDIS', 'JS1')},
    ('qfp_mc68lc040', 'qfp_mc68040v'): {
        ('6', 'TRST', 'LOC'), ('26', 'JS0', 'NC'), ('23', 'PCLK', 'JS2'),
        ('20', 'GND', 'LFO'), ('25', 'GND', 'SCD'),
        ('16', 'GND', 'VCC'), ('84', 'GND', 'VCC'), ('140', 'GND', 'VCC')},
    ('qfp_mc68040v', 'qfp_mc68ec040v'): {('10', 'MDIS', 'JS1')},
}


# ------------------------------------------------------------ extraction ----
def words(page):
    """(x0, y0, x1, y1, text) of every word, from the top left, in points."""
    xml = subprocess.run(['pdftotext', '-bbox', '-f', str(page), '-l', str(page),
                          SRC, '-'], capture_output=True, text=True,
                         check=True).stdout
    return [(float(a), float(b), float(c), float(d), html.unescape(t)) for a, b, c, d, t
            in re.findall(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" '
                          r'yMax="([\d.]+)">(.*?)</word>', xml)]


def lines(page):
    """(x0, y0, x1, y1, turned, text) of every line, with its direction."""
    xml = subprocess.run(['mutool', 'draw', '-q', '-F', 'stext', '-o', '-', SRC,
                          str(page)], capture_output=True, text=True,
                         check=True).stdout
    out = []
    for m in re.finditer(r'<line bbox="([^"]*)" wmode="\d" dir="([^"]*)">(.*?)</line>',
                         xml, re.S):
        x0, y0, x1, y1 = map(float, m.group(1).split())
        dy = float(m.group(2).split()[1])
        text = html.unescape(''.join(re.findall(r'c="([^"]*)"', m.group(3))))
        # U+FFFD: two stray glyphs on the quad flat packs with no Unicode
        # mapping, beside pins 43 and 59. They carry no pin.
        text = text.replace('�', '').strip()
        if text:
            out.append((x0, y0, x1, y1, abs(dy) > 0.9, text))
    return out


def rules(page):
    """Short straight lines: (horizontal?, from, to, at)."""
    xml = subprocess.run(['mutool', 'draw', '-q', '-F', 'trace', '-o', '-', SRC,
                          str(page)], capture_output=True, text=True,
                         check=True).stdout
    out = []
    for m in re.finditer(r'<(stroke|fill)_path ([^>]*)>(.*?)</\1_path>', xml, re.S):
        if 'curveto' in m.group(3):
            continue
        a, b, c, d, e, f = map(float, re.search(r'transform="([^"]*)"',
                                                m.group(2)).group(1).split())
        pts = [(a * float(u) + c * float(v) + e, b * float(u) + d * float(v) + f)
               for u, v in re.findall(r'<(?:moveto|lineto) x="([^"]*)" y="([^"]*)"',
                                      m.group(3))]
        if not pts:
            continue
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        w, h = max(xs) - min(xs), max(ys) - min(ys)
        if 2 < w < 45 and h < 1.3:
            out.append((True, min(xs), max(xs), (min(ys) + max(ys)) / 2))
        elif 2 < h < 45 and w < 1.3:
            out.append((False, min(ys), max(ys), (min(xs) + max(xs)) / 2))
    return out


def overbarred(box, turned, bars):
    """The share of the label's length under an overbar, 0 for none."""
    x0, y0, x1, y1 = box
    best = 0
    for horizontal, lo, hi, at in bars:
        if horizontal and not turned and y0 - 4 < at < y0 + 2.5:
            span = min(hi, x1) - max(lo, x0)
            best = max(best, span / (x1 - x0))
        elif not horizontal and turned and x0 - 2 < at < x0 + 3:
            span = min(hi, y1) - max(lo, y0)
            best = max(best, span / (y1 - y0))
    return round(best, 2)


# ---------------------------------------------------------- the drawings ----
def read_pga(page):
    """{pin: (label as printed, overbarred)} of one grid array."""
    w = words(page)
    nums = collections.defaultdict(list)
    for q in w:
        if re.fullmatch(r'\d{1,2}', q[4]):
            nums[round(q[1])].append(q)
    axis = [v for v in nums.values()
            if sorted(int(q[4]) for q in v) == list(range(1, 19))]
    assert len(axis) == 1, page
    ybottom = axis[0][0][1]
    cols = {int(q[4]): (q[0] + q[2]) / 2 for q in axis[0]}
    rows = {q[4]: q[1] for q in w
            if len(q[4]) == 1 and q[4] in ROWS and q[0] < 100 and q[1] < ybottom}
    assert ''.join(sorted(rows, key=rows.get)) == ROWS, (page, rows)
    bars = rules(page)
    pins, caption = {}, []
    for x0, y0, x1, y1, t in w:
        if not (min(rows.values()) + 3 < y0 < ybottom - 2 and x0 > 95):
            continue
        cx = (x0 + x1) / 2
        # The middle of the grid is empty but for the drawing's caption.
        if 200 < cx < 420 and 200 < y0 < 420:
            caption.append(t)
            continue
        # A label sits 10 pt below its row letter, under its pin circle.
        r = min(rows, key=lambda k: abs(rows[k] + 10 - y0))
        c = min(cols, key=lambda k: abs(cols[k] - cx))
        assert abs(rows[r] + 10 - y0) < 4 and abs(cols[c] - cx) < 7, (page, t)
        pin = '%s%d' % (r, c)
        assert pin not in pins, (page, pin, t, pins[pin])
        pins[pin] = (t, overbarred((x0, y0, x1, y1), False, bars))
    assert caption[-6:] == ['18', 'X', '18', 'CAVITY', 'DOWN', 'PGA'], caption
    return pins


def read_qfp(page):
    """{pin: (label as printed, overbarred)} of one quad flat pack, and the
    pin numbers the drawing prints with the pins they were found beside."""
    ls = lines(page)
    numeric = lambda t: re.fullmatch(r'\d{1,3}', t)
    marks = {int(l[5]): l[:4] for l in ls if numeric(l[5])}
    left, right = marks[139][0], marks[92][2]
    top, bottom = marks[138][1], marks[1][3]
    # Only numbers printed around the body are pin numbers.
    marks = {n: b for n, b in marks.items()
             if left - 5 < b[0] < right + 5 and top - 5 < b[1] < bottom + 5}
    labels = [l for l in ls if not numeric(l[5])]
    sides = [
        (sorted((l for l in labels if l[4] and l[1] >= bottom - 1
                 and left - 5 < l[0] < right + 5), key=lambda l: l[0]), 1, 0),
        (sorted((l for l in labels if not l[4] and l[0] >= right - 1
                 and top - 5 < l[1] < bottom + 5), key=lambda l: -l[1]), 47, 1),
        (sorted((l for l in labels if l[4] and l[3] <= top + 1
                 and left - 5 < l[0] < right + 5), key=lambda l: -l[0]), 93, 0),
        (sorted((l for l in labels if not l[4] and l[2] <= left + 1
                 and top - 5 < l[1] < bottom + 5), key=lambda l: l[1]), 139, 1),
    ]
    bars = rules(page)
    pins, centre = {}, {}
    for side, first, axis in sides:
        assert len(side) == 46, (page, first, [l[5] for l in side])
        for i, l in enumerate(side):
            n = first + i
            pins[str(n)] = (l[5], overbarred(l[:4], l[4], bars))
            centre[n] = (l[axis] + l[axis + 2]) / 2
    found = {}
    for n, b in marks.items():
        axis = 0 if (n - 1) // 46 in (0, 2) else 1
        c = (b[axis] + b[axis + 2]) / 2
        side = [k for k in centre if (k - 1) // 46 == (n - 1) // 46]
        found[n] = min(side, key=lambda k: abs(centre[k] - c))
    return pins, found


def power_table(page):
    """{(group, GND or VCC): [pins]} from the table under a drawing."""
    w = words(page)
    head = [q for q in w if q[4] == 'Group']
    if not head:
        return None
    hy = head[0][1]
    groups = [(q[1], {'PLL': 'PLL', 'Internal': 'Internal Logic',
                      'Output': 'Output Drivers'}[q[4]])
              for q in w if q[4] in ('PLL', 'Internal', 'Output') and q[1] > hy]
    entries = [q for q in w if hy + 3 < q[1] <= max(g[0] for g in groups) + 40
               and re.fullmatch(r'[A-T]?\d{1,3},?', q[4])]
    # The GND and VCC columns are divided by the widest strip of the table
    # no entry crosses.
    xs = sorted({round(q[0]) for q in entries} | {round(q[2]) for q in entries})
    gap = max((b - a, (a + b) / 2) for a, b in zip(xs, xs[1:])
              if not any(q[0] < (a + b) / 2 < q[2] for q in entries))[1]
    out = {}
    for x0, y0, x1, y1, t in entries:
        group = max((g for g in groups if g[0] <= y0 + 2), key=lambda g: g[0])[1]
        out.setdefault((group, 'VCC' if x0 > gap else 'GND'), []).append(t.rstrip(','))
    return out


def read_bsdl():
    """The PIN_MAP_STRING of the boundary-scan description in Section 6
    (PDF pages 134-136): {port: [pins]}, vectors in index order."""
    text = subprocess.run(['pdftotext', '-layout', '-f', '134', '-l', '136', SRC,
                           '-'], capture_output=True, text=True, check=True).stdout
    text = text[text.index('constant PGA_18x18'):]
    text = text[:text.index('";')]
    body = ''.join(re.findall(r'"([^"]*)"', text))
    out = {}
    for port, pins in re.findall(r'(\w+)\s*:\s*(\([^)]*\)|\w+)', body):
        out[port] = [p.strip() for p in pins.strip('()').split(',')]
    return out


# -------------------------------------------------------------- assembly ----
def normalise(label):
    """(signal, marks): the asterisks of the MC68040V drawings are notes."""
    stars = re.search(r'\*+$', label)
    name = label[:stars.start()] if stars else label
    return SPELLING.get(name, name), stars.group() if stars else ''


def read_all():
    drawn, found, starred, printed = {}, {}, {}, collections.Counter()
    for col, parts, pkg, para, folio, page, kind in PACKAGES:
        if col.endswith('ec040v'):
            continue
        if kind == 'pga':
            raw = read_pga(page)
        else:
            raw, found[col] = read_qfp(page)
        pins = {}
        for pin, (label, bar) in raw.items():
            name, stars = normalise(label)
            if name != label.rstrip('*'):
                printed[(label.rstrip('*'), name, col)] += 1
            if stars:
                starred.setdefault(col, {})[pin] = (name, stars)
            pins[pin] = (name, bar)
        drawn[col] = pins
    # The MC68EC040V: the shared drawing, with the one-star pin renamed.
    for v in ('pga_mc68040v', 'qfp_mc68040v'):
        text = subprocess.run(['pdftotext', '-layout', '-f', str(dict(
            (c, p) for c, *_, p, k in PACKAGES)[v]), '-l', str(dict(
                (c, p) for c, *_, p, k in PACKAGES)[v]), SRC, '-'],
            capture_output=True, text=True, check=True).stdout
        assert SHARED_NOTE in re.sub(r'\s+', ' ', text), v
        one = [p for p, (n, s) in starred[v].items() if s == '*']
        assert len(one) == 1 and drawn[v][one[0]][0] == 'MDIS', (v, one)
        ec = dict(drawn[v])
        # The overbar drawn is MDIS's; whether JS1 has one, it does not say.
        ec[one[0]] = ('JS1', None)
        drawn[v.replace('040v', 'ec040v')] = ec
    return drawn, found, starred, printed


# ---------------------------------------------------------------- checks ----
def check(drawn, found):
    report = []
    # Every pin once, and the right number of them.
    for col, pins in drawn.items():
        want = 184 if col.startswith('qfp') else 182 if col.endswith('v') else 179
        assert len(pins) == want, (col, len(pins))
    # The printed pin numbers fall on the pins the count gives them.
    for col, marks in found.items():
        assert all(n == k for n, k in marks.items()), (col, marks)
        report.append('%s: %d printed pin numbers, every one beside its pin'
                      % (col, len(marks)))

    # The boundary-scan pin map against the MC68040 grid array.
    bsdl = read_bsdl()
    names = {'R_W': 'R/W'}
    by_pin = {}
    for port, pins in bsdl.items():
        if port[1:] in ('GND', 'VDD'):
            for p in pins:
                by_pin[p] = 'GND' if port.endswith('GND') else 'VCC'
        elif len(pins) == 1:
            by_pin[pins[0]] = names.get(port, port)
        else:
            for i, p in enumerate(pins):
                by_pin[p] = '%s%d' % (port, i)
    mine = {p: n for p, (n, _) in drawn['pga_mc68040'].items()}
    assert by_pin == mine, sorted(set(by_pin.items()) ^ set(mine.items()))
    report.append('pga_mc68040: all %d pins agree with the boundary-scan pin map '
                  'of Section 6' % len(mine))

    # The power-pin tables against the drawings.
    for col, parts, pkg, para, folio, page, kind in PACKAGES:
        if col.endswith('ec040v') and kind == 'pga':
            continue
        table = power_table(page)
        if table is None:
            report.append('%s: no power-pin table printed' % col)
            continue
        pins = {p: n for p, (n, _) in drawn[col].items()}
        wrong = set()
        for (group, rail), listed in table.items():
            for p in listed:
                if pins[p] != rail:
                    wrong.add(p)
        for p, n in pins.items():
            if n in ('VCC', 'GND') and not any(p in v for (g, r), v in table.items()
                                              if r == n):
                wrong.add(p)
        assert wrong == TABLE_FAULTS.get(page, set()), (col, wrong)
        report.append('%s: power-pin table agrees with the drawing%s' % (
            col, '' if not wrong else ' but for %s, drawn as %s and listed as GND'
            % (', '.join(sorted(wrong)), ', '.join(pins[p] for p in sorted(wrong)))))

    # The differences between parts.
    for changes in (PGA_CHANGES, QFP_CHANGES):
        for (a, b), want in changes.items():
            pa = {p: n for p, (n, _) in drawn[a].items()}
            pb = {p: n for p, (n, _) in drawn[b].items()}
            got = {(p, pa.get(p), pb.get(p)) for p in set(pa) | set(pb)
                   if pa.get(p) != pb.get(p)}
            assert got == want, (a, b, sorted(got ^ want, key=str))
    # The two packages of each part carry the same signals.
    for part in ('mc68lc040', 'mc68ec040', 'mc68040v', 'mc68ec040v'):
        pga = collections.Counter(n for n, _ in drawn['pga_' + part].values()
                                  if n not in POWER)
        qfp = collections.Counter(n for n, _ in drawn['qfp_' + part].values()
                                  if n not in POWER)
        assert pga == qfp, (part, pga - qfp, qfp - pga)
    report.append('each part carries the same signals in both its packages')

    # Each signal is overbarred everywhere or nowhere.
    # A bar covers none of a label, three quarters or more of it (the rest
    # is an asterisk, or slack in the box), or - over R/W - the W alone.
    bars = collections.defaultdict(set)
    for col, pins in drawn.items():
        for p, (n, bar) in pins.items():
            if n not in POWER and bar is not None:
                bars[n].add('no' if bar == 0 else 'yes' if bar >= 0.7 else
                            'W only' if n == 'R/W' and 0.4 < bar < 0.6 else bar)
    mixed = sorted(n for n, b in bars.items() if len(b) > 1)
    assert not mixed, mixed
    low = {n: b.pop() for n, b in bars.items()}
    report.append('%d signals overbarred (active low) in every drawing that '
                  'carries them, the rest in none'
                  % sum(v != 'no' for v in low.values()))
    return report, low


# --------------------------------------------------------------- writing ----
def sort_pins(pins):
    def key(p):
        m = re.fullmatch(r'([A-T])(\d+)', p)
        return (ROWS.index(m.group(1)), int(m.group(2))) if m else (0, int(p))
    return sorted(pins, key=key)


def table_rows(drawn, low):
    by_signal = {col: collections.defaultdict(list) for col in drawn}
    for col, pins in drawn.items():
        for p, (n, _) in pins.items():
            by_signal[col][n].append(p)
    seen = {n for col in by_signal for n in by_signal[col]}
    assert seen <= set(SIGNALS), seen - set(SIGNALS)
    rows = []
    for s in SIGNALS:
        r = {'signal': s, 'active_low': low.get(s, '')}
        for col, *_ in PACKAGES:
            r[col] = ', '.join(sort_pins(by_signal[col].get(s, [])))
        rows.append(r)
    return rows


def write_csv(rows):
    cols = ['signal', 'active_low'] + [c for c, *_ in PACKAGES]
    with open(os.path.join(HERE, 'pin-assignments.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, cols, lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    with open(os.path.join(HERE, 'pin-assignment-packages.csv'), 'w',
              newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['column', 'part', 'package', 'paragraph', 'printed_page',
                    'pdf_page', 'pins'])
        for col, parts, pkg, para, folio, page, kind in PACKAGES:
            w.writerow([col, parts, pkg, para, folio, page,
                        184 if kind == 'qfp' else 182 if col.endswith('v') else 179])
    print('pin-assignments.csv: %d rows; pin-assignment-packages.csv: %d rows'
          % (len(rows), len(PACKAGES)))


MD_HEAD = """# M68040 family — pin assignments by package

Section 12.2 of the M68040 user's manual (PDF pages 352–358, printed pages 12-2 to
12-8) draws the pin assignment of every package — four pin grid arrays and three
184-pin quad flat packs, seven drawings for five parts. This puts them side by side: one
row per signal, one column per part and package, and in each cell the pin that carries
the signal.

**An empty cell (—) means the package has no such pin.** That is different from `NC`, a
pin the package has and leaves unconnected. `VCC` and `GND` occupy dozens of pins each;
the main table counts them, and [Power and ground](#power-and-ground) lists them.

**The drawings are taken as printed, and one of the addendum's corrections is already
in them:** pin S6 of the grid arrays (pin 10 of the quad flat packs) is drawn as `MDIS`
— `JS1` on the MC68EC040 and MC68EC040V — and that is how it appears here. It is the
power-pin tables under the drawings that list it as ground, wrongly; see
[below](#what-the-drawings-show).

Signals marked † are active low: the drawings set an overbar over them. `R/W` ‡ has its
overbar over the W alone — high for read, low for write. The CSV's `active_low` column
says the same: `yes`, `no` or `W only`.

The same data is in [`pin-assignments.csv`](pin-assignments.csv), with the package
columns described in [`pin-assignment-packages.csv`](pin-assignment-packages.csv). All
three are written by [`make-pin-assignments.py`](make-pin-assignments.py).

## The packages

| Column | Part | Package | Paragraph | Page (printed / PDF) | Pins |
|---|---|---|---|---|--:|
"""

MD_NOTES = """
## How the drawings were read

The drawings have a real text layer, so nothing here was read by eye. A grid array's
label is assigned to the row letter level with its pin circle and the column number
under its centre (bottom view, rows T at the top to A, columns 1 to 18), and no cell may
be claimed twice. A quad flat pack's labels are counted anticlockwise from pin 1, the
first on the bottom edge at the left (top view), 46 to a side; each drawing prints some
two dozen pin numbers around its body, and every one of them falls beside the pin the
count gives it. Overbars are drawn as lines, not set as text, so a label is taken as
active low when a short line runs along its top edge.

`make-pin-assignments.py` writes nothing unless all of the following hold:

- **Section 6's boundary-scan description agrees with the MC68040 grid array on every
  one of its 179 pins.** Its `PIN_MAP_STRING` places each signal and each of the 67
  power pins; it is an independent statement of the same pinout, written for test
  tools rather than drawn.
- **The power-pin table under each drawing agrees with the drawing**, except for the one
  pin described below.
- **Each part's drawing differs from the one it is described against in exactly the
  pins the manual says** — the MC68LC040 renames `DLE` to `JS0`; the MC68EC040 also
  renames `MDIS` to `JS1`; the MC68040V and MC68EC040V lose `PCLK` (to `JS2`) and
  `TRST`, and gain `LFO`, `LOC` and `SCD` — with the exceptions described below.
- **Each part's two packages carry the same signals.**
- **Every signal is overbarred in every drawing that carries it, or in none.**

## What the drawings show

- **The addendum's S6 correction, confirmed — and its page numbers corrected.** The
  power-pin tables on pages 12-2, 12-3 and 12-4 list grid-array pin S6 as Internal Logic
  ground, while the drawings above them put `MDIS` (`JS1` on the MC68EC040) there.
  Section 6's boundary-scan map settles it: `MDIS` is S6, and S6 is not among its 12
  internal-logic grounds. The 1998 addendum reports this for pages 12-2, 12-3 and
  **12-5**; 12-5 is correct, and the third faulty page is **12-4**. Appendix B says the
  MC68EC040's `JS1` "cannot float" and must be tied to GND or V<sub>CC</sub> — an input,
  then, not a ground pin.
- **The same mistake in the quad flat pack tables, which the addendum does not
  mention.** Pages 12-6 and 12-7 list pin 10 under Internal Logic ground; the drawings
  put `MDIS` (`JS1` on the MC68EC040) on pin 10.
- **The MC68040V and MC68EC040V quad flat pack moves three ground pins to
  V<sub>CC</sub>** — 16, 84 and 140, which the other two quad flat packs draw as `GND`
  and their tables list among the output-driver grounds. The grid array of the same
  parts makes no such change, and page 12-8 prints no power-pin table to confirm it.
  These columns show the pins as drawn.
- **Both drawings of the MC68040V and MC68EC040V leave the `JS0` position unconnected**
  — grid-array pin T9, quad-flat-pack pin 26 — although Section 1 says the MC68040V
  renames `DLE` to `JS0`, and Figure C-1, the signal groups of the two parts, lists
  `JS0`. The drawings print `NC`.
- **They lose `TRST` differently in their two packages.** Appendix C says neither part
  has a `TRST` pin. The grid array prints its position T3 as `N/C` and puts the three
  new signals on pins of their own (D4, K4, M4) inside the ring; the quad flat pack,
  which cannot grow, puts `LOC` on `TRST`'s pin 6 and `LFO` and `SCD` on two former
  grounds, 20 and 25.
- **The MC68040V/MC68EC040V grid array prints `N/C` on one unconnected pin (T3) and `NC`
  on the other (T9).** Both are `NC` here.
- **The three quad flat packs print the test data output `TD0`, with a zero**, on pin 2.
  The grid arrays, Table 5-1 and the boundary-scan description all spell it `TDO`, as
  it is here.
- **The MC68EC040V has no drawing of its own.** The MC68040V drawings mark `MDIS` with
  an asterisk and say "On MC68EC040V this pin is called JS1"; the `*_mc68ec040v` columns
  are those drawings with that one pin renamed. The double asterisks on `JS2` and on two
  grounds (grid array B4 and S10, quad flat pack 28 and 132) mark pins "in the JTAG scan
  chain. On an MC68040 design JS2 = GND; on an MC68060 design JS2 = CLK."
- **There is no MC68040 quad flat pack**, matching §12.1, which offers the FE package
  only as the MC68LC040, MC68EC040 and MC68040V.
"""


def write_md(rows, drawn):
    out = [MD_HEAD.rstrip('\n')]
    for col, parts, pkg, para, folio, page, kind in PACKAGES:
        out.append('| `%s` | %s | %s | %s | %s / %d | %d |' % (
            col, parts, pkg, para, folio, page, len(drawn[col])))
    heads = [c for c, *_ in PACKAGES]
    out += ['', '## Pins by signal', '',
            '| Signal | ' + ' | '.join('`%s`' % c for c in heads) + ' |',
            '|---|' + ':-:|' * len(heads)]
    for r in rows:
        name = '`%s`' % r['signal'] + (' †' if r['active_low'] == 'yes' else
                                       ' ‡' if r['active_low'] == 'W only' else '')
        if r['signal'] in ('VCC', 'GND'):
            cells = ['%d pins' % len(r[c].split(', ')) for c in heads]
        else:
            cells = [r[c] or '—' for c in heads]
        out.append('| %s | %s |' % (name, ' | '.join(cells)))
    out += ['', '## Power and ground', '']
    for col, parts, pkg, para, folio, page, kind in PACKAGES:
        r = {x['signal']: x[col] for x in rows}
        out += ['**`%s`** (%s, %s)' % (col, parts, pkg), '',
                '- `VCC`: %s' % r['VCC'], '- `GND`: %s' % r['GND'], '']
    out.append(MD_NOTES.rstrip('\n') + '\n')
    with open(os.path.join(HERE, 'pin-assignments.md'), 'w') as f:
        f.write('\n'.join(out))
    print('pin-assignments.md: %d rows' % len(rows))


def main():
    if not os.path.exists(SRC):
        sys.exit('%s not found - see the root README for how to identify it' % SRC)
    drawn, found, starred, printed = read_all()
    for (was, now, col), n in sorted(printed.items()):
        print('   %s: printed "%s", taken as %s' % (col, was, now))
    report, low = check(drawn, found)
    for line in report:
        print('   ' + line)
    rows = table_rows(drawn, low)
    write_csv(rows)
    write_md(rows, drawn)


if __name__ == '__main__':
    sys.exit(main())
