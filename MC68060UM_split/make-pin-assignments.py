#!/usr/bin/env python3
"""Write pin-assignments.csv, pin-assignment-packages.csv and pin-assignments.md.

The MC68060, MC68LC060 and MC68EC060 are pin compatible, and were packaged
four ways, drawn in three documents:

  * the 223-location pin grid array (RC suffix), MC68060UM.pdf §13.2.1,
    PDF page 356, printed 13-2;
  * the 208-pin ceramic quad flat pack (FE suffix), §13.2.2, PDF page 357,
    printed 13-3. The addendum to the manual (MC68060UMAD/AD, 25 March 1998)
    withdraws it for all three parts, and the errata sheet's item G4
    replaces it with:
  * a 240-pin CQFP, for the MC68LC060 and MC68EC060 only, which the manual
    does not describe; MC68060PP2.pdf, a one-page "MC68060 240 PIN CQFP (TOP
    VIEW)" drawing, does;
  * a 304-ball TBGA, for the MC68LC060 and MC68EC060, drawn by
    MC68060ZUPOD.pdf ("TBGA 304 BALL DEFINITION", Rev D, 12/7/98), whose
    case outline is MC68060CO.pdf (Case 1137B-01). The manual's §12.2 gives
    its θJC but nothing else about it.

All four have a real text layer, so the pins are read from it:

  * the grid array's labels sit under their pin circles, between the row
    letters printed down the left (T at the top to A, no I or O) and the
    column numbers printed along the bottom (1 to 18). Unconnected
    locations have neither a circle nor a label; the boundary-scan
    description lists them;
  * a quad flat pack's labels are set horizontally down the left and right
    sides and turned through 90 degrees along the top and bottom, and are
    counted anticlockwise (top view). The 208-pin drawing starts at the top
    of the left side, 52 pins a side; the 240-pin one at the left of the
    bottom side, 60 a side. Each prints some pin numbers around its body,
    and every one must fall on the pin the count gives it;
  * the ball grid array's balls are drawn as circles on a 23 x 23 grid,
    four deep around the edge, with a label under each. The sheet prints
    only its corner balls' names - A1 top left, A23 top right, AC1 and AC23
    below - so rows are letters from the top (A to AC, without I, O, Q, S,
    X or Z) and columns numbers from the left. The case outline,
    MC68060CO.pdf, prints that lettering and numbering, and is checked for it.

Active-low signals are marked by an overbar, drawn as a line; a label
counts as overbarred when a short line runs along its top edge - horizontal
over a horizontal label, vertical beside a turned one.

The drawings are checked against what the manual says elsewhere: the
boundary-scan description of §9.1.6, whose pin map places every signal and
power pin of the grid array and lists its unconnected locations; the
power-pin tables under the two manual drawings; the counts printed in their
centres; and each other - every package must carry the same 122 signals,
each overbarred in every drawing that overbars anything, or in none. Every
disagreement is either listed below as a known source fault, with the
reason, or stops the script.
"""
import collections
import csv
import html
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
UM = os.path.join(ROOT, 'MC68060UM.pdf')
PP2 = os.path.join(ROOT, 'MC68060PP2.pdf')
ZUPOD = os.path.join(ROOT, 'MC68060ZUPOD.pdf')
CO = os.path.join(ROOT, 'MC68060CO.pdf')

PGA_ROWS = 'TSRQPNMLKJHGFEDCBA'
BGA_ROWS = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'J', 'K', 'L', 'M', 'N',
            'P', 'R', 'T', 'U', 'V', 'W', 'Y', 'AA', 'AB', 'AC']

# (column, parts, package, source, printed page, PDF page, pins, status)
PACKAGES = [
    ('pga', 'MC68060, MC68LC060, MC68EC060',
     '223-location PGA (RC suffix), 206 pins', 'MC68060UM §13.2.1', '13-2', 356,
     206, 'offered (§13.1)'),
    ('cqfp208', 'MC68060, MC68LC060, MC68EC060', '208-pin CQFP (FE suffix)',
     'MC68060UM §13.2.2', '13-3', 357, 208,
     'withdrawn: addendum MC68060UMAD/AD (25 March 1998); errata G4'),
    ('cqfp240', 'MC68LC060, MC68EC060', '240-pin CQFP',
     'MC68060PP2', '', 1, 240,
     'replaces the 208-pin CQFP for the MC68LC060 and MC68EC060 (errata G4)'),
    ('tbga304', 'MC68LC060, MC68EC060', '304-ball TBGA (Case 1137B-01)',
     'MC68060ZUPOD Rev D (12/7/98); case outline MC68060CO',
     '', 1, 304, 'not in the manual but for its θJC (§12.2); sheet marked '
     '"Motorola Confidential"'),
]

# Spellings that name the same thing as another spelling. The 208-pin CQFP
# and the TBGA print RST0 and TD0 with zeros where the grid array, Table 2-1
# and the boundary-scan description have the letter O; the TBGA calls the
# clock CLKIN; the 240-pin CQFP prints unconnected pins N/C.
SPELLING = {'TD0': 'TDO', 'RST0': 'RSTO', 'CLKIN': 'CLK', 'N/C': 'NC'}

# Rows, in the order of the signal index, Table 2-1, numbered signals low
# to high. 122 signals, as the drawings' captions count them.
SIGNALS = (
    ['A%d' % i for i in range(32)] + ['CLA'] + ['D%d' % i for i in range(32)] +
    ['TT0', 'TT1', 'TM0', 'TM1', 'TM2', 'TLN0', 'TLN1', 'UPA0', 'UPA1', 'R/W',
     'SIZ0', 'SIZ1', 'LOCK', 'LOCKE', 'CIOUT', 'BS0', 'BS1', 'BS2', 'BS3',
     'TS', 'TIP', 'SAS', 'TA', 'TRA', 'TEA', 'TBI', 'TCI', 'SNOOP',
     'BR', 'BG', 'BGR', 'BTT', 'BB', 'CDIS', 'MDIS', 'RSTI', 'RSTO',
     'IPL0', 'IPL1', 'IPL2', 'IPEND', 'AVEC',
     'PST0', 'PST1', 'PST2', 'PST3', 'PST4', 'CLK', 'CLKEN',
     'JTAG', 'TCK', 'TMS', 'TDI', 'TDO', 'TRST', 'THERM1', 'THERM0'])
POWER = ['EVDD', 'EVSS', 'IVDD', 'IVSS', 'NC']
NOTES = {'MDIS': 'JS0 on the MC68EC060, for boundary scan only (Appendix B)',
         'CLK': 'CLKIN in the TBGA drawing',
         'RSTO': 'RST0 in the CQFP-208 and TBGA drawings',
         'TDO': 'TD0 in the CQFP-208 and TBGA drawings'}
assert len(SIGNALS) == 122


# ---------------------------------------------------- known source faults ----
# The boundary-scan pin map names three pins JTAGENB, the compliance-enable
# inputs: T4, which the drawing labels JTAG, and F15 and S10, which it labels
# IVSS and the power table lists among the internal-logic grounds. Its
# COMPLIANCE_PATTERNS requires all three at 0 for IEEE 1149.1 operation, which
# two ground pins always are - a description of the board, not a fault.
JTAGENB_GROUNDS = {'F15', 'S10'}

# The power table under the 208-pin CQFP lists pin 53 twice, as internal-
# logic ground and as internal-logic VCC, and omits pins 45 and 54 from VCC.
# The drawing has IVDD on 45 and 54 and IVSS on 53, which gives the caption's
# 36 IVDD/IVSS (the table's lists give 35, one of them twice) and pairs every
# IVDD with an IVSS beside it, as on the other 14 pairs. The drawing is
# taken; the table's VCC entry must differ from it in exactly this way.
TABLE_FAULTS = {('cqfp208', 'Internal Logic', 'VCC'): ({'53'}, {'45', '54'})}

# The TBGA sheet's overbars disagree with the other three drawings, and with
# Table 2-1's descriptions, on four signals: LOCKE and CLKEN have none, and
# the two thermal-resistor connections, which are not logic signals at all,
# have one each (THERM0's covering only part of the name). The other three
# drawings are taken.
BAR_FAULTS = {('tbga304', 'LOCKE'): 'no', ('tbga304', 'CLKEN'): 'no',
              ('tbga304', 'THERM1'): 'yes', ('tbga304', 'THERM0'): 'partial'}


# ------------------------------------------------------------ extraction ----
def words(src, page):
    """(x0, y0, x1, y1, text) of every word, from the top left, in points."""
    xml = subprocess.run(['pdftotext', '-bbox', '-f', str(page), '-l', str(page),
                          src, '-'], capture_output=True, text=True,
                         check=True).stdout
    return [(float(a), float(b), float(c), float(d), html.unescape(t)) for a, b, c, d, t
            in re.findall(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" '
                          r'yMax="([\d.]+)">(.*?)</word>', xml)]


def lines(src, page):
    """(x0, y0, x1, y1, turned, text) of every horizontal or turned line."""
    xml = subprocess.run(['mutool', 'draw', '-q', '-F', 'stext', '-o', '-', src,
                          str(page)], capture_output=True, text=True,
                         check=True).stdout
    out = []
    for m in re.finditer(r'<line bbox="([^"]*)" wmode="\d" dir="([^"]*)">(.*?)</line>',
                         xml, re.S):
        x0, y0, x1, y1 = map(float, m.group(1).split())
        dx, dy = map(float, m.group(2).split())
        if abs(dx) > 0.1 and abs(dy) > 0.1:
            continue        # the diagonal "QFP PACKAGE NOT AVAILABLE"
        text = html.unescape(''.join(re.findall(r'c="([^"]*)"', m.group(3))))
        text = text.replace('\ufffd', '').strip()
        if text:
            out.append((x0, y0, x1, y1, abs(dy) > 0.9, text))
    return out


def trace(src, page):
    return subprocess.run(['mutool', 'draw', '-q', '-F', 'trace', '-o', '-', src,
                           str(page)], capture_output=True, text=True,
                          check=True).stdout


def paths(src, page):
    """(curved?, x0, y0, x1, y1) of every stroked or filled subpath.

    A path is split at each moveto: the 240-pin CQFP draws all the
    overbars of a side as one path of many short strokes.
    """
    out = []
    for m in re.finditer(r'<(stroke|fill)_path ([^>]*)>(.*?)</\1_path>',
                         trace(src, page), re.S):
        a, b, c, d, e, f = map(float, re.search(r'transform="([^"]*)"',
                                                m.group(2)).group(1).split())
        for sub in re.split(r'(?=<moveto )', m.group(3)):
            pts = [(a * float(u) + c * float(v) + e, b * float(u) + d * float(v) + f)
                   for u, v in re.findall(r'(?:<moveto x|<lineto x|x3)="([^"]*)" '
                                          r'(?:y|y3)="([^"]*)"', sub)]
            if pts:
                xs, ys = [p[0] for p in pts], [p[1] for p in pts]
                out.append(('curveto' in sub, min(xs), min(ys), max(xs), max(ys)))
    return out


def rules(src, page):
    """Short straight lines: (horizontal?, from, to, at)."""
    out = []
    for curved, x0, y0, x1, y1 in paths(src, page):
        w, h = x1 - x0, y1 - y0
        if curved:
            continue
        if 2 < w < 45 and h < 1.3:
            out.append((True, x0, x1, (y0 + y1) / 2))
        elif 2 < h < 45 and w < 1.3:
            out.append((False, y0, y1, (x0 + x1) / 2))
    return out


def circles(src, page):
    """Centres of the small round marks of a grid drawing."""
    return [((x0 + x1) / 2, (y0 + y1) / 2) for curved, x0, y0, x1, y1
            in paths(src, page) if curved and 4 < x1 - x0 < 8 and 4 < y1 - y0 < 8]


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
def read_pga():
    """{pin: (label, overbar)} of the grid array, and its caption."""
    page = 356
    w = words(UM, page)
    nums = collections.defaultdict(list)
    for q in w:
        if re.fullmatch(r'\d{1,2}', q[4]):
            nums[round(q[1])].append(q)
    axis = [v for v in nums.values()
            if sorted(int(q[4]) for q in v) == list(range(1, 19))]
    assert len(axis) == 1
    ybottom = axis[0][0][1]
    cols = {int(q[4]): (q[0] + q[2]) / 2 for q in axis[0]}
    rows = {q[4]: q[1] for q in w
            if len(q[4]) == 1 and q[4] in PGA_ROWS and q[0] < 100 and q[1] < ybottom}
    assert ''.join(sorted(rows, key=rows.get)) == PGA_ROWS, rows
    bars = rules(UM, page)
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
        assert abs(rows[r] + 10 - y0) < 4 and abs(cols[c] - cx) < 7, t
        pin = '%s%d' % (r, c)
        assert pin not in pins, (pin, t, pins[pin])
        pins[pin] = (t, overbarred((x0, y0, x1, y1), False, bars))
    # Every label has a circle above it, and there is no other circle.
    marks = {('%s%d' % (min(rows, key=lambda k: abs(rows[k] + 3 - y)),
                        min(cols, key=lambda k: abs(cols[k] - x))))
             for x, y in circles(UM, page)}
    assert marks == set(pins), set(pins) ^ marks
    return pins, ' '.join(caption)


def read_qfp(src, page, per_side, first_side):
    """{pin: (label, overbar)} of one quad flat pack, and the pin numbers the
    drawing prints with the pins they were found beside.

    first_side is where pin 1 is: 'left' (top of the left side) or 'bottom'
    (left of the bottom side). Either way the count runs anticlockwise.
    """
    ls = lines(src, page)
    numeric = lambda t: re.fullmatch(r'\d{1,3}', t)
    marks = [l for l in ls if numeric(l[5]) and 1 <= int(l[5]) <= 4 * per_side]
    left, right = min(l[0] for l in marks), max(l[2] for l in marks)
    top, bottom = min(l[1] for l in marks), max(l[3] for l in marks)
    labels = [l for l in ls if not numeric(l[5])]
    side = {
        'bottom': sorted((l for l in labels if l[4] and l[1] >= bottom - 1
                          and left - 15 < l[0] < right + 15), key=lambda l: l[0]),
        'right': sorted((l for l in labels if not l[4] and l[0] >= right - 1
                         and top - 15 < l[1] < bottom + 15), key=lambda l: -l[1]),
        'top': sorted((l for l in labels if l[4] and l[3] <= top + 1
                       and left - 15 < l[0] < right + 15), key=lambda l: -l[0]),
        'left': sorted((l for l in labels if not l[4] and l[2] <= left + 1
                        and top - 15 < l[1] < bottom + 15), key=lambda l: l[1]),
    }
    order = ['left', 'bottom', 'right', 'top']
    order = order[order.index(first_side):] + order[:order.index(first_side)]
    bars = rules(src, page)
    pins, centre = {}, {}
    for k, name in enumerate(order):
        axis = 0 if name in ('top', 'bottom') else 1
        assert len(side[name]) == per_side, (src, name, len(side[name]))
        for i, l in enumerate(side[name]):
            n = 1 + k * per_side + i
            pins[str(n)] = (l[5], overbarred(l[:4], l[4], bars))
            centre[n] = (name, (l[axis] + l[axis + 2]) / 2)
    found = {}
    for b in marks:
        n = int(b[5])
        name = order[(n - 1) // per_side]
        axis = 0 if name in ('top', 'bottom') else 1
        c = (b[axis] + b[axis + 2]) / 2
        near = [k for k in centre if centre[k][0] == name]
        found.setdefault(n, []).append(min(near, key=lambda k: abs(centre[k][1] - c)))
    return pins, found


def check_case_outline():
    """The TBGA's case outline, Case 1137B-01, prints the bottom view's row
    letters and column numbers and the ball count: the grid read_tbga
    assumes, which the ball-definition sheet does not print."""
    text = subprocess.run(['pdftotext', '-raw', CO, '-'], capture_output=True,
                          text=True, check=True).stdout
    assert 'CASE 1137B' in text, 'not the TBGA case outline'
    flat = ' '.join(text.split())
    assert ' '.join(str(c) for c in range(1, 24)) + ' ' + ' '.join(BGA_ROWS) in flat
    assert '304X' in flat
    return 'tbga304: the case outline, Case 1137B-01, has the same 23 x 23 grid, ' \
        'rows %s to %s without I, O, Q, S, X or Z, and 304 balls' % (BGA_ROWS[0],
                                                                    BGA_ROWS[-1])


def read_tbga():
    """{ball: (label, overbar)} of the ball grid array."""
    w = words(ZUPOD, 1)
    balls = circles(ZUPOD, 1)
    # The corner names are printed outside the grid; A1 is also a signal.
    gx0, gx1 = min(x for x, _ in balls), max(x for x, _ in balls)
    corners = {q[4]: q for q in w if q[4] in ('A1', 'A23', 'AC1', 'AC23')
               and not gx0 - 5 < (q[0] + q[2]) / 2 < gx1 + 5}
    assert corners['A1'][0] < corners['A23'][0] and corners['A1'][1] < corners['AC1'][1]
    assert corners['AC1'][0] < corners['AC23'][0], corners
    # 23 rows and 23 columns of centres; anything off them is not a ball.
    ys = sorted({round(y) for _, y in balls})
    xs = sorted({round(x) for x, _ in balls})
    rowy = [y for y in ys if sum(1 for _, b in balls if round(b) == y) >= 8]
    colx = [x for x in xs if sum(1 for a, _ in balls if round(a) == x) >= 8]
    assert len(rowy) == 23 and len(colx) == 23, (rowy, colx)
    grid = {}
    for x, y in balls:
        if round(x) in colx and round(y) in rowy:
            r, c = rowy.index(round(y)), colx.index(round(x))
            grid['%s%d' % (BGA_ROWS[r], c + 1)] = (x, y)
    ring = {b for b in grid
            if min(BGA_ROWS.index(re.match(r'[A-Z]+', b).group()),
                   int(re.search(r'\d+', b).group()) - 1) < 4
            or max(BGA_ROWS.index(re.match(r'[A-Z]+', b).group()),
                   int(re.search(r'\d+', b).group()) - 1) > 18}
    assert ring == set(grid) and len(grid) == 304, len(grid)
    bars = rules(ZUPOD, 1)
    pins = {}
    for x0, y0, x1, y1, t in w:
        if (x0, y0, x1, y1, t) in corners.values() or y0 < rowy[0] - 2 \
                or y0 > rowy[-1] + 20:
            continue
        cx = (x0 + x1) / 2
        # under its ball: the nearest ball above the label's top edge
        above = [(b, p) for b, p in grid.items() if p[1] < y0 and abs(p[0] - cx) < 10]
        if not above:
            continue
        ball, (bx, by) = min(above, key=lambda bp: (y0 - bp[1][1]) + abs(bp[1][0] - cx))
        if y0 - by > 20:
            continue        # the caption in the middle
        assert ball not in pins, (ball, t, pins[ball])
        pins[ball] = (t, overbarred((x0, y0, x1, y1), False, bars))
    assert set(pins) == set(grid), set(grid) ^ set(pins)
    return pins


def power_table(page):
    """{(group, GND or VCC): [pins]} from the table under a manual drawing."""
    w = words(UM, page)
    head = [q for q in w if q[4].lower() == 'groups']
    hy = head[0][1]
    groups = [(q[1], {'Internal': 'Internal Logic', 'Output': 'Output Drivers'}[q[4]])
              for q in w if q[4] in ('Internal', 'Output') and q[1] > hy]
    entries = [q for q in w if hy + 3 < q[1] <= max(g[0] for g in groups) + 40
               and re.fullmatch(r'(?:[A-T]?\d{1,3},?)+', q[4])]
    # The GND and VCC columns are divided by the widest strip of the table
    # no entry crosses.
    xs = sorted({round(q[0]) for q in entries} | {round(q[2]) for q in entries})
    gap = max((b - a, (a + b) / 2) for a, b in zip(xs, xs[1:])
              if not any(q[0] < (a + b) / 2 < q[2] for q in entries))[1]
    out = {}
    for x0, y0, x1, y1, t in entries:
        # a group's name is centred on its two or three lines of pins
        group = min(groups, key=lambda g: abs(g[0] - y0))[1]
        for p in filter(None, t.split(',')):
            out.setdefault((group, 'VCC' if x0 > gap else 'GND'), []).append(p)
    return out


def read_bsdl():
    """The PGA_18x18 PIN_MAP_STRING of §9.1.6: {port: [pins]}, vectors in
    index order, and the no-connects its comment lists."""
    text = subprocess.run(['pdftotext', '-layout', '-f', '279', '-l', '281', UM,
                           '-'], capture_output=True, text=True, check=True).stdout
    nc = re.search(r'No-connects:(.*?)\n\s*--\s*\n', text, re.S).group(1)
    nc = re.findall(r'[A-T]\d{1,2}', nc)
    text = text[text.index('constant PGA_18x18'):]
    text = text[:text.index('";') + 1]
    body = ''.join(re.findall(r'"([^"]*)"', text))
    out = {}
    for port, pins in re.findall(r'(\w+)\s*:\s*(\([^)]*\)|\w+)', body):
        out[port] = [p.strip() for p in pins.strip('()').split(',')]
    return out, nc


# -------------------------------------------------------------- assembly ----
def normalise(label):
    return SPELLING.get(label, label)


def read_all():
    raw = {}
    raw['pga'], caption = read_pga()
    raw['cqfp208'], f208 = read_qfp(UM, 357, 52, 'left')
    raw['cqfp240'], f240 = read_qfp(PP2, 1, 60, 'bottom')
    raw['tbga304'] = read_tbga()
    drawn, printed = {}, collections.Counter()
    for col, pins in raw.items():
        drawn[col] = {}
        for pin, (label, bar) in pins.items():
            name = normalise(label)
            if name != label:
                printed[(label, name, col)] += 1
            drawn[col][pin] = (name, bar)
    return drawn, {'cqfp208': f208, 'cqfp240': f240}, printed, caption


# ---------------------------------------------------------------- checks ----
def check(drawn, found, caption):
    report = []

    # Every printed pin number is beside the pin the count gives it.
    for col, marks in found.items():
        bad = {n: f for n, f in marks.items() if n not in f}
        assert not bad, (col, bad)
        report.append('%s: %d printed pin numbers, each beside its pin'
                      % (col, len(marks)))

    # The names are the 122 signals and the power and NC names.
    for col, pins in drawn.items():
        names = collections.Counter(n for n, _ in pins.values())
        odd = set(names) - set(SIGNALS) - set(POWER)
        assert not odd, (col, odd)
        missing = set(SIGNALS) - set(names)
        twice = {n for n in SIGNALS if names[n] > 1}
        assert not missing and not twice, (col, missing, twice)
        report.append('%s: %d pins, the 122 signals once each, %s'
                      % (col, len(pins), ', '.join('%d %s' % (names[p], p)
                                                    for p in POWER if names[p])))

    # The grid array against the boundary-scan description.
    bsdl, nc = read_bsdl()
    pga = drawn['pga']
    ports = {'R_W': ['R/W'], 'JTAGENB': ['JTAG', None, None]}
    seen = set()
    for port, pins in bsdl.items():
        if port in ('EVDD', 'EVSS', 'IVDD', 'IVSS'):
            names = [port] * len(pins)
        elif port in ports:
            names = ports[port]
        elif len(pins) > 1:
            names = ['%s%d' % (port, i) for i in range(len(pins))]
        else:
            names = [port]
        for name, pin in zip(names, pins):
            seen.add(pin)
            if name is None:
                assert pin in JTAGENB_GROUNDS and pga[pin][0] == 'IVSS', pin
                continue
            assert pga.get(pin, (None,))[0] == name, (port, pin, name, pga.get(pin))
    assert seen == set(pga), set(pga) ^ seen
    assert len(nc) == 17 and not set(nc) & set(pga), nc
    report.append('pga: the boundary-scan pin map agrees on all %d pins; its 17 '
                  'no-connects have neither circle nor label' % len(pga))
    counts = collections.Counter(n for n, _ in pga.values())
    want = ('223 PIN LOCATIONS—206 USED 18 x 18 CAVITY DOWN PGA 122 SIGNAL PINS '
            '50 EVDD/EVSS 34 IVDD/IVSS 17 NO CONNECT')
    assert caption == want, caption
    assert (counts['EVDD'] + counts['EVSS'], counts['IVDD'] + counts['IVSS'],
            len(pga) + len(nc)) == (50, 34, 223)

    # The power-pin tables under the manual's two drawings.
    for col, page in (('pga', 356), ('cqfp208', 357)):
        table = power_table(page)
        pins = drawn[col]
        for (group, rail), listed in sorted(table.items()):
            want = {('Internal Logic', 'GND'): 'IVSS', ('Internal Logic', 'VCC'): 'IVDD',
                    ('Output Drivers', 'GND'): 'EVSS', ('Output Drivers', 'VCC'): 'EVDD'}
            name = want[(group, rail)]
            drawn_as = {p for p, (n, _) in pins.items() if n == name}
            extra, missing = TABLE_FAULTS.get((col, group, rail), (set(), set()))
            assert (set(listed) - drawn_as, drawn_as - set(listed)) == (extra, missing), \
                (col, group, rail, set(listed) - drawn_as, drawn_as - set(listed))
            assert len(listed) == len(set(listed)), (col, group, rail)
        faults = [k for k in TABLE_FAULTS if k[0] == col]
        report.append('%s: the power table under the drawing agrees with it%s'
                      % (col, ' but for the known fault in %s %s'
                         % faults[0][1:] if faults else ''))
    q = collections.Counter(n for n, _ in drawn['cqfp208'].values())
    assert (q['EVDD'] + q['EVSS'], q['IVDD'] + q['IVSS']) == (50, 36), q

    # Overbars: a signal is overbarred in every drawing that marks any, or none.
    low, bars = {}, {}
    for col, pins in drawn.items():
        for pin, (n, bar) in pins.items():
            if n in SIGNALS:
                bars.setdefault(n, {})[col] = bar
    marking = [c for c in drawn if any(b for p in drawn[c].values() for b in [p[1]])]
    for n, by in bars.items():
        kinds = {c: 'yes' if b >= 0.7 else 'W only' if 0.3 < b < 0.7 else 'no' if b == 0
                 else '?' for c, b in by.items() if c in marking}
        for (col, sig), was in BAR_FAULTS.items():
            if sig == n:
                assert kinds.pop(col) == {'partial': 'W only'}.get(was, was), (col, n)
        assert len(set(kinds.values())) == 1, (n, by)
        low[n] = kinds[marking[0]]
    report.append('overbars agree in all %d drawings that draw them (%s), but '
                  'for the TBGA\'s four known faults; %d signals active low'
                  % (len(marking), ', '.join(marking),
                     sum(1 for v in low.values() if v == 'yes')))
    return report, low


# --------------------------------------------------------------- writing ----
def sort_pins(pins):
    def key(p):
        m = re.fullmatch(r'([A-Z]+)(\d+)', p)
        if m and m.group(1) in BGA_ROWS and len(p) > 0:
            return (0, BGA_ROWS.index(m.group(1)), int(m.group(2)))
        return (1, 0, int(p))
    return sorted(pins, key=key)


def sort_pga(pins):
    return sorted(pins, key=lambda p: (PGA_ROWS.index(p[0]), int(p[1:])))


def table_rows(drawn, low):
    by_signal = {col: collections.defaultdict(list) for col in drawn}
    for col, pins in drawn.items():
        for p, (n, _) in pins.items():
            by_signal[col][n].append(p)
    rows = []
    for s in SIGNALS + POWER:
        r = {'signal': s, 'active_low': low.get(s, ''), 'note': NOTES.get(s, '')}
        for col, *_ in PACKAGES:
            pins = by_signal[col].get(s, [])
            r[col] = ', '.join(sort_pga(pins) if col == 'pga' else sort_pins(pins))
        rows.append(r)
    return rows


def write_csv(rows, nc):
    rows = [dict(r) for r in rows]
    for r in rows:
        if r['signal'] == 'NC':
            r['pga'] = ', '.join(sort_pga(nc))
    cols = ['signal', 'active_low'] + [c for c, *_ in PACKAGES] + ['note']
    with open(os.path.join(HERE, 'pin-assignments.csv'), 'w', newline='') as f:
        w = csv.DictWriter(f, cols, lineterminator='\n')
        w.writeheader()
        w.writerows(rows)
    with open(os.path.join(HERE, 'pin-assignment-packages.csv'), 'w',
              newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['column', 'parts', 'package', 'source', 'printed_page',
                    'pdf_page', 'pins', 'status'])
        for row in PACKAGES:
            w.writerow(row)
    print('pin-assignments.csv: %d rows; pin-assignment-packages.csv: %d rows'
          % (len(rows), len(PACKAGES)))
    return rows


MD_HEAD = """# M68060 family — pin assignments by package

The MC68060, MC68LC060 and MC68EC060 are pin compatible (Appendices A and B), and were
drawn in four packages by three documents. This puts the four drawings side by side: one
row per signal, one column per package, and in each cell the pin that carries the signal.

**Two of the four packages are not in the manual, and one of the manual's two is
withdrawn** — the addendum to the manual and the errata sheet are applied here, as the
`status` of each package says:

- the **208-pin CQFP** of §13.2.2 is no longer offered, for any of the three parts
  ([addendum MC68060UMAD/AD](README.md#erratum-ad1), 25 March 1998; the page itself
  carries a diagonal "QFP PACKAGE NOT AVAILABLE — UPDATED 3/25/98"). It is kept here,
  as printed, for boards built before then;
- the errata sheet's item [G4](README.md#erratum-g4) replaces it with a **240-pin CQFP**,
  for the MC68LC060 and MC68EC060 only — "the full 68060 with FPU will only be offered
  in the PGA package". Its pinout is the one-page drawing `MC68060PP2.pdf`;
- the **304-ball TBGA**, also MC68LC060 and MC68EC060 only, is drawn by
  `MC68060ZUPOD.pdf` ("TBGA 304 BALL DEFINITION", Rev D, 12/7/98, marked "Motorola
  Confidential"), and its case outline, Case 1137B-01, by `MC68060CO.pdf`; the manual
  mentions it only for its θ<sub>JC</sub> in §12.2.

**An empty cell (—) means the package has no such pin.** `EVDD`/`EVSS` (output-driver
power and ground) and `IVDD`/`IVSS` (internal logic) occupy dozens of pins each; the main
table counts them, and [Power, ground and unconnected pins](#power-ground-and-unconnected-pins)
lists them. `NC` is a location the package has and leaves unconnected; the grid array's
are listed by the boundary-scan description, since the drawing leaves them blank.

Signals marked † are active low: the drawings set an overbar over them. `R/W` ‡ has its
overbar over the W alone. The CSV's `active_low` column says the same: `yes`, `no` or
`W only`. `MDIS` is called `JS0` on the MC68EC060, "for boundary scan purposes only"
(Appendix B).

The same data is in [`pin-assignments.csv`](pin-assignments.csv), with the package
columns described in [`pin-assignment-packages.csv`](pin-assignment-packages.csv). All
three are written by [`make-pin-assignments.py`](make-pin-assignments.py).

## The packages

| Column | Parts | Package | Source | Page (printed / PDF) | Pins | Status |
|---|---|---|---|---|--:|---|
"""

MD_NOTES = """
## How the drawings were read

All four drawings have a real text layer, so nothing here was read by eye. A grid
array's label is assigned to the row letter level with its pin circle and the column
number under its centre (rows T at the top to A, columns 1 to 18), and every label must
have a circle above it and every circle a label. A quad flat pack's labels are counted
anticlockwise (top view) — the 208-pin from the top of its left side, 52 a side, the
240-pin from the left of its bottom side, 60 a side — and every pin number the drawing
prints around its body (12 and 25 of them) falls beside the pin the count gives it. The
ball grid array's 304 balls are circles on a 23 × 23 grid four deep around the edge;
each label goes to the ball above it, and every ball has one. The sheet prints only its
corner balls' names, so the rest are numbered on the lettering its case outline prints:
rows A to AC from the top, without I, O, Q, S, X or Z, and columns 1 to 23. Overbars are drawn as
lines, not set as text, so a label is taken as active low when a short line runs along
its top edge.

`make-pin-assignments.py` writes nothing unless all of the following hold:

- **§9.1.6's boundary-scan description agrees with the grid array on every one of its
  206 pins**, and its list of 17 no-connects is exactly the drawing's blank locations.
  Its `PIN_MAP_STRING` places each signal and each power pin; it is an independent
  statement of the same pinout, written for test tools rather than drawn.
- **The grid array's caption adds up**: 223 locations, 206 used, 122 signal pins, 50
  EVDD/EVSS, 34 IVDD/IVSS, 17 no-connects. The 208-pin CQFP's: 122, 50 and 36.
- **The power-pin tables under the manual's two drawings agree with the drawings**, pin
  for pin, but for one known fault.
- **The TBGA's case outline has the grid assumed for it**: 304 balls, rows A to AC and
  columns 1 to 23.
- **Every package carries the same 122 signals, once each.**
- **Every signal is overbarred in every drawing, or in none**, but for four known faults
  of the TBGA sheet.

## What the drawings show

- **`JTAGENB` in the boundary-scan description is three pins** — T4, which the drawing
  labels `JTAG`, and F15 and S10, which it labels `IVSS`. The description's
  `COMPLIANCE_PATTERNS` requires all three low for IEEE 1149.1 operation, which two
  ground pins always are; the table here shows F15 and S10 as `IVSS`, as drawn.
- **The 208-pin CQFP and the TBGA print `RST0` and `TD0` with zeros**, and the TBGA calls
  the clock `CLKIN`. The grid array, Table 2-1 and the boundary-scan description spell
  them `RSTO`, `TDO` and `CLK`, as they are here.
- **The 240-pin CQFP prints its unconnected pins `N/C`**; they are `NC` here.
- **The TBGA sheet's overbars are wrong on four signals.** It draws none over `LOCKE` and
  `CLKEN`, which the other three drawings overbar, and draws one over `THERM1` and part of
  one over `THERM0`, the thermal resistor's two ends, which none of the others does. The
  other three drawings are taken.
- **The power table under the 208-pin CQFP lists pin 53 twice and omits 45 and 54.**
  Its internal-logic V<sub>CC</sub> entry reads "1, 18, 32, 53, 63, …", and 53 is also
  among its internal-logic grounds. The drawing puts `IVDD` on 45 and 54 and `IVSS` on
  53: that makes the 36 IVDD/IVSS the drawing's caption counts (the table's lists make
  35, one of them twice), and pairs every `IVDD` with an `IVSS` beside it, as at the
  other fourteen pairs. The drawing is taken.
"""


def write_md(rows, drawn, report):
    out = [MD_HEAD.rstrip('\n')]
    for col, parts, pkg, src, folio, page, pins, status in PACKAGES:
        out.append('| `%s` | %s | %s | %s | %s | %d | %s |' % (
            col, parts, pkg, src, '%s / %d' % (folio, page) if folio else '—',
            pins, status))
    heads = [c for c, *_ in PACKAGES]
    out += ['', '## Pins by signal', '',
            '| Signal | ' + ' | '.join('`%s`' % c for c in heads) + ' |',
            '|---|' + ':-:|' * len(heads)]
    for r in rows:
        if r['signal'] in POWER:
            continue
        name = '`%s`' % r['signal'] + (' †' if r['active_low'] == 'yes' else
                                       ' ‡' if r['active_low'] == 'W only' else '')
        out.append('| %s | %s |' % (name, ' | '.join(r[c] or '—' for c in heads)))
    for r in rows:
        if r['signal'] in POWER:
            out.append('| `%s` | %s |' % (r['signal'], ' | '.join(
                '%d pins' % len(r[c].split(', ')) if r[c] else '—' for c in heads)))
    out += ['', '## Power, ground and unconnected pins', '']
    for col, parts, pkg, *_ in PACKAGES:
        r = {x['signal']: x[col] for x in rows}
        out += ['**`%s`** (%s, %s)' % (col, parts, pkg), '']
        out += ['- `%s`: %s' % (p, r[p]) for p in POWER if r[p]]
        out.append('')
    out.append(MD_NOTES.rstrip('\n') + '\n')
    with open(os.path.join(HERE, 'pin-assignments.md'), 'w') as f:
        f.write('\n'.join(out))
    print('pin-assignments.md: %d rows' % len(rows))


def main():
    for path in (UM, PP2, ZUPOD, CO):
        if not os.path.exists(path):
            sys.exit('%s not found - see the root README for how to identify it'
                     % path)
    drawn, found, printed, caption = read_all()
    for (was, now, col), n in sorted(printed.items()):
        print('   %s: printed "%s" %d time%s, taken as %s'
              % (col, was, n, '' if n == 1 else 's', now))
    report, low = check(drawn, found, caption)
    report.append(check_case_outline())
    for line in report:
        print('   ' + line)
    rows = table_rows(drawn, low)
    _, nc = read_bsdl()
    rows = write_csv(rows, nc)
    write_md(rows, drawn, report)


if __name__ == '__main__':
    sys.exit(main())
