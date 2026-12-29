#!/usr/bin/env python3
"""Write the electrical specification CSVs of Section 12, with the errata applied.

Section 12 specifies the MC68060, MC68LC060 and MC68EC060 together, at 50,
66 and 75 MHz (the 75 MHz grade is sold as MC68LC060 and MC68EC060 only -
see the ordering table, 13.1). Its output table distinguishes two columns
per grade - "Pad Starts at 5.5 V" and "Pad Starts at VCC", for a pin that a
5 V device may have left at 5.5 V - so the AC data is written long: one row
per specification, grade and pad column.

The tables are parsed rather than transcribed, with the same geometry as
the MC68040 directory's: every line that carries limits is a row, and each
other fragment of text is given to the row nearest it on the page, because a
characteristic too long for one line is centred on its row.

The errata sheet (68060 ERRATA Rev 4.0, 10/18/96) and its "Spec Changes"
correct a number of these limits. It predates this edition's Section 12,
which already prints some of the corrections. CORRECTIONS below lists every
numeric one, with what this edition prints; each is either applied, already
printed, or superseded by a later printed value that is the safer of the
two. The result is in two places:

  * ac-electrical-specifications.csv and power-dissipation.csv carry the
    printed limits (printed_min, printed_max, printed_value) beside the
    limits to design to (min, max, value), and the errata applied;
  * errata-corrections.csv lists every correction and its outcome.

check-spec-csv.py re-reads the same pages through poppler and compares.
"""
import csv
import os
import re
import subprocess

import pdftext

HERE = os.path.dirname(os.path.abspath(__file__))

PAGES = {'maximum-ratings': 343, 'thermal': 343, 'power': 343, 'dc': 344,
         'clock': 345, 'output': 346, 'input': 347}

AC_COLS = ['table', 'pdf_page', 'printed_page', 'num', 'footnotes',
           'characteristic', 'grade', 'pad', 'condition', 'printed_min',
           'printed_max', 'min', 'max', 'unit', 'errata', 'errata_scope']
NUM = re.compile(r'^[0-9]{1,2}[a-z]?$')
NONE = ('—', '–')   # both print "no limit"; Section 12 uses either


def folio_of(page):
    for line in pdftext.lines_of(page):
        text = pdftext.text_of(line)
        if "USER'S MANUAL" in text.replace('’', "'"):
            words = text.split()
            return words[-1] if words[0] == 'MOTOROLA' else words[0]
    return ''


def reading_order(tokens):
    """Tokens sorted into lines top to bottom, and left to right within one."""
    lines = []
    for t in sorted(tokens, key=lambda t: t[4]):
        if lines and t[4] - lines[-1][0][4] <= 2.0:
            lines[-1].append(t)
        else:
            lines.append([t])
    return [t for line in lines for t in sorted(line, key=lambda t: t[0])]


def dehyphenate(text):
    """Rejoin a word broken across the lines of a characteristic.

    "Imped- ance" and "Assert- ed" are one word; "pre- driven" is the
    hyphenated "pre-driven" that the output table also prints whole.
    """
    return re.sub(r'\b(\w+)- ([a-z]\w*)',
                  lambda m: m.group(1) + ('-' if m.group(1).lower() == 'pre'
                                          else '') + m.group(2), text)


# ---------------------------------------------------------- the AC tables ----
def header_of(lines):
    """The Num line, the Min/Max line under it, their columns and the unit's."""
    n = next(i for i, l in enumerate(lines) if l and l[0][2] == 'Num')
    m = next(i for i in range(n, n + 5)
             if lines[i] and all(t[2].rstrip('.') in ('Min', 'Max')
                                 for t in lines[i] if t[3] != 'sup'))
    cols = [((t[0] + t[1]) / 2, t[2].rstrip('.')) for t in lines[m]]
    unit = [(t[0] + t[1]) / 2 for t in lines[n] if t[2] == 'Unit'][0]
    return n, m, cols, unit


def labels_of(lines, n, m, cols):
    """The speed grade and the pad column of each pair of limit columns.

    Grades are printed "50 MHz" above the Num line. The output table names
    its pad columns on the lines between Num and Min/Max, "at 5.5 V" and "at
    VCC" closing the two headings; each pair takes the nearest.
    """
    grades, pads = [], []
    for line in lines[max(0, n - 3):n]:
        for a, b in zip(line, line[1:]):
            if b[2] == 'MHz' and re.match(r'^[0-9.]+$', a[2]):
                grades.append(((a[0] + b[1]) / 2, a[2]))
    for line in lines[n:m]:
        for t in line:
            if t[2] == '5.5':
                pads.append(((t[0] + t[1]) / 2, '5.5 V'))
            elif t[2] == 'VCC':
                pads.append(((t[0] + t[1]) / 2, 'VCC'))
    out = []
    for j in range(0, len(cols), 2):
        x = (cols[j][0] + cols[j + 1][0]) / 2
        assert (cols[j][1], cols[j + 1][1]) == ('Min', 'Max'), cols
        g = min(grades, key=lambda g: abs(g[0] - x))[1]
        p = min(pads, key=lambda p: abs(p[0] - x))[1] if pads else ''
        out.append((g, p))
    return out


def read_ac(table, page):
    """One AC table, as one record per row, grade and pad column."""
    lines = pdftext.lines_of(page)
    n, m, cols, unit_x = header_of(lines)
    labels = labels_of(lines, n, m, cols)
    edge = min(x for x, _ in cols) - 14
    # characteristics start 6 pt right of the end of "Num"
    num_edge = lines[n][0][1] + 3

    body = []
    for line in lines[m + 1:]:
        text = pdftext.text_of(line)
        if text.startswith('NOTE'):
            break
        body += line

    # Every baseline in the limit columns is a row; a raised marker there
    # belongs to a cell - the "0 (note 2)" of the minimum frequency.
    anchors = []
    for t in sorted((t for t in body if t[0] >= edge and t[3] != 'sup'),
                    key=lambda t: t[4]):
        if anchors and abs(t[4] - anchors[-1]['y']) <= 6.0:
            anchors[-1]['values'].append(t)
        else:
            anchors.append({'y': t[4], 'values': [t], 'num': '', 'marks': [],
                            'words': [], 'numcol': []})

    def nearest(y):
        return min(anchors, key=lambda a: abs(a['y'] - y))

    for t in body:
        row = nearest(t[4])
        if t[0] >= edge:
            if t[3] == 'sup':
                row['marks'].append(t[2])
        elif t[0] < num_edge:
            row['numcol'].append(t)
        else:
            row['words'].append(t)

    # In the number column the lowest token is the number and anything set
    # above it is a footnote marker: the manual prints "114", note 4 of
    # specification 11, a line above the number.
    out = []
    for a in anchors:
        if a['numcol']:
            low = max(t[4] for t in a['numcol'])
            for t in sorted(a['numcol'], key=lambda t: t[0]):
                if low - t[4] <= 1.5 and t[3] != 'sup':
                    a['num'] += t[2]
                else:
                    a['marks'].append(t[2])
        assert not a['num'] or NUM.match(a['num']), a['num']
        characteristic = dehyphenate(pdftext.text_of(reading_order(a['words'])))
        unit, cells = '', {}
        for t in a['values']:
            mid = (t[0] + t[1]) / 2
            if abs(mid - unit_x) < 12:
                unit = t[2]
                continue
            j = min(range(len(cols)), key=lambda k: abs(cols[k][0] - mid))
            assert j not in cells, (page, a['num'], t)
            cells[j] = '—' if t[2] in NONE else t[2]
        marks = sorted(set(a['marks']), key=lambda s: (len(s), s))
        for j in range(0, len(cols), 2):
            grade, pad = labels[j // 2]
            out.append({'table': table, 'pdf_page': page,
                        'printed_page': folio_of(page), 'num': a['num'],
                        'footnotes': ','.join(marks),
                        'characteristic': characteristic, 'grade': grade,
                        'pad': pad, 'condition': '',
                        'printed_min': cells.get(j, ''),
                        'printed_max': cells.get(j + 1, ''),
                        'unit': unit})
    return out


# ----------------------------------------------------------- table notes ----
NOTE_COLS = ['table', 'marker', 'applies_to', 'text']
NOTE_START = re.compile(r'^(\*|[0-9])\.?\s*(?=[A-Z“"])(.*)$')
# Notes whose marker is not printed against a row of an AC table. The rest
# are found from the rows' footnotes.
NOTE_TARGETS = {
    ('power', '1'): 'whole table (marker on the heading)',
    ('power', '2'): 'whole table (marker on the heading)',
    ('power', '3'): 'cells printed "Note 3"',
    ('dc', '*'): 'the two Capacitance rows',
    ('output', '2'): '"Pad Starts at 5.5 V" column headings',
    ('input', ''): 'whole table',
}



def read_notes(table, page, after):
    """The notes under one table: "1.Text" or "* Text", one per paragraph.

    The input table has a single unnumbered "NOTE:", recorded with marker "".
    """
    lines = pdftext.lines_of(page)
    start = next(i for i, l in enumerate(lines)
                 if pdftext.text_of(l).startswith(after))
    out, started, single = [], False, False
    for line in lines[start + 1:]:
        text = pdftext.text_of(line)
        if "USER'S MANUAL" in text.replace('’', "'") or \
                text.startswith('Figure') or re.match(r'^12\.\d ', text):
            if started:
                break
            continue
        if text in ('NOTES:', 'NOTE:'):
            started, single = True, text == 'NOTE:'
            if single:
                out.append({'table': table, 'marker': '', 'text': ''})
            continue
        if not started:
            if not text.startswith('* '):
                continue
            started = True
        m = NOTE_START.match(text)
        if m and not single:
            out.append({'table': table, 'marker': m.group(1),
                        'text': m.group(2).strip()})
        elif out and line[0][0] < 140:
            out[-1]['text'] = (out[-1]['text'] + ' ' + text).strip()
        else:
            break
    for note in out:
        text = dehyphenate(note['text'])
        text = re.sub(r'\s+([,.;”])', r'\1', text)
        note['text'] = text
        note['applies_to'] = NOTE_TARGETS.get((table, note['marker']), '')
    return out


# ------------------------------------------- the tables without grades ----
DC_COLS = ['table', 'pdf_page', 'printed_page', 'characteristic', 'symbol',
           'min', 'max', 'value', 'unit']


def read_static(table, page, labels, after):
    """A Characteristic (or Description) / Symbol / ... table.

    Each baseline in the cell columns is a row, and each fragment of the
    characteristic goes to the row nearest it. The maximum ratings table has
    a block of prose set beside it; everything right of the Unit column is
    dropped.
    """
    lines = pdftext.lines_of(page)
    start = next(i for i, l in enumerate(lines)
                 if pdftext.text_of(l).startswith(after))
    h = next(i for i in range(start, len(lines))
             if [t[2] for t in lines[i]][1:len(labels) + 1] == labels)
    header = lines[h]
    cols = {t[2]: (t[0] + t[1]) / 2 for t in header[1:len(labels) + 1]}
    edge = min(cols.values()) - 18
    cut = cols['Unit'] + 22

    body = []
    for line in lines[h + 1:]:
        # a raised marker belongs to the heading of the next table
        line = [t for t in line if t[0] < cut and t[3] != 'sup']
        if not line:
            continue
        text = pdftext.text_of(line)
        if "USER'S MANUAL" in text.replace('’', "'") or \
                re.match(r'^12\.[0-9]', text) or text.startswith(('*', 'NOTE')) \
                or re.fullmatch(r'[0-9, ]+', text):
            # the last: the "1, 2" raised over the next table's heading
            break
        body += line

    anchors = []
    for t in sorted((t for t in body if t[0] >= edge), key=lambda t: t[4]):
        if anchors and abs(t[4] - anchors[-1]['y']) <= 6.0:
            anchors[-1]['cells'].append(t)
        else:
            anchors.append({'y': t[4], 'cells': [t], 'words': []})
    for t in body:
        if t[0] < edge:
            min(anchors, key=lambda a: abs(a['y'] - t[4]))['words'].append(t)

    out = []
    for a in anchors:
        cells, k = {}, None
        for t in reading_order(a['cells']):
            mid = (t[0] + t[1]) / 2
            # "VCC+4" is set as two words, the second under the Unit heading
            if not (t[2].startswith('+') and k):
                k = min(cols, key=lambda c: abs(cols[c] - mid))
            joiner = '' if t[2].startswith('+') else ' '
            cells[k] = (cells.get(k, '') + joiner + t[2]).strip()
        words = reading_order(a['words'])
        out.append({'table': table, 'pdf_page': page,
                    'printed_page': folio_of(page),
                    'characteristic': pdftext.text_of(words),
                    'symbol': cells.get('Symbol', ''),
                    'min': '—' if cells.get('Min') in NONE else cells.get('Min', ''),
                    'max': '—' if cells.get('Max') in NONE else cells.get('Max', ''),
                    'value': cells.get('Value', ''), 'unit': cells.get('Unit', '')})
    return out


# -------------------------------------------------------- power dissipation ----
POWER_COLS = ['pdf_page', 'printed_page', 'device', 'grade', 'condition', 'mode',
              'footnotes', 'printed_value', 'value', 'unit', 'errata',
              'errata_scope']


def read_power(page):
    """Section 12.3: three parts across, each at its grades; modes down.

    Each row of values sits between two lines of conditions, the supply and
    temperature above it and the mode below.
    """
    lines = pdftext.lines_of(page)
    s = next(i for i, l in enumerate(lines)
             if pdftext.text_of(l).startswith('12.3 POWER DISSIPATION'))
    devices = [((t[0] + t[1]) / 2, t[2]) for t in lines[s + 1]
               if t[2].startswith('MC68')]
    marks = [t[2].rstrip(',') for t in lines[s - 1] if t[3] == 'sup'] \
        if pdftext.text_of(lines[s - 1]).replace(' ', '') == '1,2' else []
    marks = marks or [w.rstrip(',') for w in
                      pdftext.text_of(lines[s - 1]).split()]
    g = next(i for i in range(s, s + 5)
             if 'MHz' in [t[2] for t in lines[i]])
    grades = []
    for a, b in zip(lines[g], lines[g][1:]):
        if b[2] == 'MHz':
            x = (a[0] + b[1]) / 2
            dev = min(devices, key=lambda d: abs(d[0] - x))[1]
            grades.append((x, dev, a[2]))
    out = []
    i = g + 1
    while not pdftext.text_of(lines[i]).startswith('NOTES'):
        line = lines[i]
        if line[0][2][0].isdigit() or line[0][2] == 'Note':
            cond = pdftext.text_of(lines[i - 1])
            mode = pdftext.text_of(lines[i + 1])
            unit = line[-1][2]
            cells = []
            for t in line[:-1]:
                if cells and t[2].isdigit() and cells[-1][2] == 'Note':
                    cells[-1] = (cells[-1][0], t[1], 'Note ' + t[2])
                else:
                    cells.append((t[0], t[1], t[2]))
            assert len(cells) == len(grades), (cells, grades)
            for (x0, x1, value), (gx, dev, grade) in zip(cells, grades):
                assert abs((x0 + x1) / 2 - gx) < 20, (value, grade, dev)
                out.append({'pdf_page': page, 'printed_page': folio_of(page),
                            'device': dev, 'grade': grade, 'condition': cond,
                            'mode': mode, 'footnotes': ','.join(marks),
                            'printed_value': value, 'unit': unit})
        i += 1
    return out


# ------------------------------------------------------------ the errata ----
MASKS = 'mask sets 1F43G and 1G65V'
EVERY = 'every mask set'
# (erratum, table, specification numbers, grades, field, value, status,
# scope). Status is what this edition prints against the erratum:
#   applied         - it prints the old value; the erratum's is used;
#   already printed - it prints the erratum's value;
#   superseded      - it prints a later value that is the safer of the two,
#                     and that is used.
# The errata sheet is dated October 1996 and speaks of 50 MHz and 66 MHz
# parts; corrections that name no grade are applied to those two, and the
# 75 MHz columns, later than the sheet, are left as printed.
CORRECTIONS = [
    ('P4', 'input', ['45a'], ['50', '66'], 'min', '2.5', 'applied', MASKS),
    ('P9', 'input', ['52'], ['50', '66'], 'min', '5', 'applied', MASKS),
    ('P12', 'output', ['21', '38'], ['50'], 'max', '18', 'applied', MASKS),
    ('P13', 'input', ['42d'], ['50', '66'], 'min', '3', 'applied', MASKS),
    ('S4', 'clock', ['55'], ['50'], 'min', '8', 'already printed', EVERY),
    ('S4', 'clock', ['55'], ['66'], 'min', '7', 'already printed', EVERY),
    # An output hold time is what the processor guarantees: the lower the
    # minimum, the less a design may assume. This edition's 2 ns is below
    # the erratum's 2.5 ns, so it stands.
    ('S5', 'output', ['12', '19', '58', '60', '62'], ['50', '66'], 'min', '2.5',
     'superseded', EVERY),
    ('S6', 'input', ['15', '41d', '51'], ['66'], 'min', '2', 'already printed',
     EVERY),
    ('S6', 'input', ['44a'], ['66'], 'min', '2', 'applied', EVERY),
    ('S12', 'output', ['18'], ['66'], 'max', '11.5', 'applied', EVERY),
    ('S13', 'input', ['17'], ['50'], 'max', '11', 'already printed', EVERY),
    ('S13', 'input', ['17'], ['66'], 'max', '9', 'already printed', EVERY),
]
# S11 adds a condition rather than changing a limit: on the exit from
# LPSTOP, specifications 41d and 51 need 3 ns at 50 MHz and 66 MHz.
CONDITIONAL = [('S11', 'input', ['41d', '51'], ['50', '66'], 'min', '3',
                'leaving LPSTOP', EVERY)]
# S14 corrects the power table: LPSTOP with CLK stopped, 175 mW at 3.465 V.
POWER_CORRECTION = ('S14', 'LPSTOP Mode, CLK Stopped Low', '175', 'applied', EVERY)

ERRATA_COLS = ['erratum', 'scope', 'table', 'pdf_page', 'printed_page', 'num',
               'characteristic', 'grade', 'pad', 'condition', 'field',
               'printed', 'erratum_value', 'status', 'value_used']

# Two corrections concern the text, not a table. Each is checked against the
# page: (erratum, scope, pdf page, what, pattern whose group is the printed
# value, erratum's value, unit).
TEXT_CORRECTIONS = [
    ('S3', EVERY, 63, 'THERM1–THERM0 resistor, temperature coefficient',
     r'approximately (\S+) Ω/°C', '2.8', 'Ω/°C'),
    ('S3', EVERY, 63, 'THERM1–THERM0 resistor, nominal resistance at 25 °C',
     r'nominal resistance of (\d+)Ω at 25°C', '780', 'Ω'),
    ('H5', MASKS, 226, 'RSTI assertion at power-on',
     r'assert RSTI for a minimum of (ten) BCLK', '11', 'BCLK cycles'),
    ('H5', MASKS, 228, 'RSTI assertion after power-on',
     r'should be asserted for at least (ten)', '11', 'BCLK periods'),
]


def page_text(page):
    return subprocess.run(['pdftotext', '-layout', '-f', str(page), '-l',
                           str(page), pdftext.SRC, '-'], capture_output=True,
                          text=True, check=True).stdout


def apply_errata(ac, power):
    rows = []
    for row in ac:
        row['min'], row['max'] = row['printed_min'], row['printed_max']
        row['errata'], row['errata_scope'] = '', ''
    for erratum, table, nums, grades, field, value, status, scope in CORRECTIONS:
        hits = [r for r in ac if r['table'] == table and r['num'] in nums
                and r['grade'] in grades]
        assert len(hits) == len(nums) * len(grades) * (2 if table == 'output' else 1), \
            (erratum, len(hits))
        for r in hits:
            printed = r['printed_' + field]
            same = float(printed) == float(value)
            assert same == (status == 'already printed'), (erratum, r['num'], printed)
            if status == 'applied':
                r[field] = value
                r['errata'] = ';'.join(filter(None, [r['errata'], erratum]))
                r['errata_scope'] = ';'.join(filter(None, [r['errata_scope'], scope]))
            rows.append({'erratum': erratum, 'scope': scope, 'table': table,
                         'pdf_page': r['pdf_page'],
                         'printed_page': r['printed_page'], 'num': r['num'],
                         'characteristic': r['characteristic'],
                         'grade': r['grade'], 'pad': r['pad'], 'condition': '',
                         'field': field, 'printed': printed,
                         'erratum_value': value, 'status': status,
                         'value_used': r[field]})
    extra = []
    for erratum, table, nums, grades, field, value, condition, scope in CONDITIONAL:
        for r in ac:
            if r['table'] == table and r['num'] in nums and r['grade'] in grades:
                new = dict(r, condition=condition, printed_min='',
                           printed_max='', errata=erratum, errata_scope=scope)
                new[field] = value
                # the erratum states one limit; the other is left empty
                new['max' if field == 'min' else 'min'] = ''
                extra.append((r, new))
                rows.append({'erratum': erratum, 'scope': scope, 'table': table,
                             'pdf_page': r['pdf_page'],
                             'printed_page': r['printed_page'], 'num': r['num'],
                             'characteristic': r['characteristic'],
                             'grade': r['grade'], 'pad': r['pad'],
                             'condition': condition, 'field': field,
                             'printed': '', 'erratum_value': value,
                             'status': 'added', 'value_used': value})
    for base, new in extra:
        ac.insert(ac.index(base) + 1, new)

    erratum, mode, value, status, scope = POWER_CORRECTION
    for r in power:
        r['value'], r['errata'], r['errata_scope'] = r['printed_value'], '', ''
        if r['mode'] == mode and r['printed_value'] != 'Note 3':
            assert r['printed_value'] == '30' and r['unit'] == 'mW', r
            r['value'], r['errata'], r['errata_scope'] = value, erratum, scope
            rows.append({'erratum': erratum, 'scope': scope, 'table': 'power',
                         'pdf_page': r['pdf_page'],
                         'printed_page': r['printed_page'], 'num': '',
                         'characteristic': '%s, %s' % (r['device'], mode),
                         'grade': r['grade'], 'pad': '',
                         'condition': r['condition'], 'field': 'value',
                         'printed': r['printed_value'], 'erratum_value': value,
                         'status': status, 'value_used': value})

    for erratum, scope, page, what, pattern, value, unit in TEXT_CORRECTIONS:
        # the ohm sign, U+2126, read as the letter omega it is equivalent to
        text = re.sub(r'\s+', ' ', page_text(page)).replace('\u2126', 'Ω')
        m = re.search(pattern, text)
        assert m, (erratum, pattern)
        printed = {'ten': '10'}.get(m.group(1), m.group(1))
        rows.append({'erratum': erratum, 'scope': scope, 'table': 'text',
                     'pdf_page': page, 'printed_page': folio_of(page), 'num': '',
                     'characteristic': '%s (%s)' % (what, unit), 'grade': '',
                     'pad': '', 'condition': '', 'field': 'value',
                     'printed': printed, 'erratum_value': value,
                     'status': 'applied', 'value_used': value})
    return rows


# ------------------------------------------------------------- assembly ----
def write(name, cols, rows):
    with open(os.path.join(HERE, name), 'w', newline='') as f:
        w = csv.DictWriter(f, cols)
        w.writeheader()
        w.writerows(rows)
    print('%-36s %4d rows' % (name + ':', len(rows)))


def main():
    ac = []
    for table in ('clock', 'output', 'input'):
        ac += read_ac(table, PAGES[table])
    notes = (read_notes('power', 343, '12.3 POWER')
             + read_notes('dc', 344, '12.4 DC')
             + read_notes('clock', 345, '12.5 CLOCK')
             + read_notes('output', 346, '12.6 OUTPUT')
             + read_notes('input', 347, '12.7 INPUT'))
    static = (read_static('maximum-ratings', 343, ['Symbol', 'Value', 'Unit'],
                          '12.1 MAXIMUM')
              + read_static('thermal', 343, ['Symbol', 'Value', 'Unit'],
                            '12.2 THERMAL')
              + read_static('dc', 344, ['Symbol', 'Min', 'Max', 'Unit'],
                            '12.4 DC'))
    power = read_power(343)
    corrections = apply_errata(ac, power)
    for note in notes:
        if note['applies_to'] or note['table'] not in ('clock', 'output', 'input'):
            continue
        nums = []
        for r in ac:
            key = r['num'] or r['characteristic']
            if r['table'] == note['table'] and note['marker'] in \
                    r['footnotes'].split(',') and key not in nums:
                nums.append(key)
        note['applies_to'] = ', '.join(nums) or 'no marker in the table'

    write('ac-electrical-specifications.csv', AC_COLS, ac)
    write('ac-table-notes.csv', NOTE_COLS, notes)
    write('dc-electrical-specifications.csv', DC_COLS, static)
    write('power-dissipation.csv', POWER_COLS, power)
    write('errata-corrections.csv', ERRATA_COLS, corrections)


if __name__ == '__main__':
    main()
