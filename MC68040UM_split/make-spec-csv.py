#!/usr/bin/env python3
"""Write the electrical specification CSVs for every device in the manual.

The M68040 user's manual specifies four parts, each in its own section with
its own tables: the MC68040 in Section 11, the MC68LC040 in Appendix A, the
MC68EC040 in Appendix B, and the 3.3 V MC68040V and MC68EC040V in Appendix C.
They are offered at different speed grades - 25/33/40 MHz, 20/25/33/40 MHz,
and 0-16.67/25/33 MHz - and only the MC68040's output table distinguishes
large-buffer from small-buffer timing, so the AC data is written long: one
row per device, specification, grade and buffer.

Like the MC68020 manual this one has a real text layer, so the tables are
parsed rather than transcribed. What makes them awkward is their layout. A
characteristic too long for one line is centred vertically on its row, so
its first line sits above the line that carries the number and the limits,
and a footnote marker is set at full size, only raised. Reading the table a
line at a time therefore attaches text to the wrong row. Instead every line
that carries limits is taken as a row, and each other fragment of text is
given to the row nearest it on the page.

check-spec-csv.py re-reads the same pages through poppler and compares.
"""
import csv
import os
import re

import pdftext

HERE = os.path.dirname(os.path.abspath(__file__))

# (device, section, {table: (first page, last page)})
DEVICES = [
    ('MC68040', '11', {'clock': (331, 331), 'output': (332, 332),
                       'input': (333, 333)}),
    ('MC68LC040', 'A', {'clock': (369, 369), 'output': (370, 370),
                        'input': (371, 371)}),
    ('MC68EC040', 'B', {'clock': (389, 389), 'output': (390, 390),
                        'input': (391, 391)}),
    ('MC68040V/MC68EC040V', 'C', {'clock': (417, 417), 'output': (418, 418),
                                  'input': (419, 419)}),
]

AC_COLS = ['device', 'table', 'pdf_page', 'printed_page', 'num', 'footnotes',
           'characteristic', 'grade', 'buffer', 'min', 'max', 'unit']

NUM = re.compile(r'^[0-9]{1,2}[a-z]?(?:,[0-9]{1,2}[a-z]?)*\*?$')
GRADE = re.compile(r'^(?:0\s*[-–]\s*)?[0-9]+(?:\.[0-9]+)?$')
STOP = ('NOTE', '*', 'MOTOROLA')


def folio_of(page):
    for line in pdftext.lines_of(page):
        text = pdftext.text_of(line)
        if "USER'S MANUAL" in text.replace('’', "'"):
            words = text.split()
            return words[-1] if words[0] == 'MOTOROLA' else words[0]
    return ''


def header_of(lines):
    """The Num / Characteristic / Min / Max ... / Unit line, and its columns."""
    for i, line in enumerate(lines):
        words = [t[2].rstrip('.') for t in line]
        if words[:1] == ['Num'] and 'Min' in words:
            cols = [((t[0] + t[1]) / 2, t[2].rstrip('.')) for t in line
                    if t[2].rstrip('.') in ('Min', 'Max')]
            unit = [(t[0] + t[1]) / 2 for t in line if t[2] == 'Unit']
            if not unit:
                # Appendix A's output table sets "Unit" on the grade line
                unit = [(t[0] + t[1]) / 2 for l in lines[max(0, i - 3):i]
                        for t in l if t[2] == 'Unit']
            return i, line, cols, unit[0]
    raise ValueError('no header')


def labels_above(lines, h, cols):
    """Which speed grade and which output buffer each limit column is under.

    The grades are printed on a line above the header as "25 MHz", or
    "0 - 16.67 MHz" for the slowest grade of Appendix C; the MC68040's output
    table adds a line of "Large" and "Small" between them and the header.
    Each column takes the label whose centre is nearest it.
    """
    grades, buffers = [], []
    for line in lines[max(0, h - 4):h]:
        toks = list(line)
        for i, t in enumerate(toks):
            if t[2] in ('MHz', 'Mhz') and i > 0:
                j = i - 1
                while j > 0 and toks[j - 1][2] in ('0', '-', '–', '0–', '0-'):
                    j -= 1
                text = ' '.join(x[2] for x in toks[j:i])
                text = re.sub(r'\s+', '', text).replace('-', '–')
                grades.append(((toks[j][0] + t[1]) / 2, text))
            if t[2].startswith(('Large', 'Small')):
                buffers.append(((t[0] + t[1]) / 2, t[2][:5].lower()))
    out = []
    for x, kind in cols:
        g = min(grades, key=lambda g: abs(g[0] - x))[1]
        b = min(buffers, key=lambda b: abs(b[0] - x))[1] if buffers else ''
        out.append((x, kind, g, b))
    return out


def reading_order(tokens):
    """Tokens sorted into lines top to bottom, and left to right within one.

    A signal name set in the overbar font sits a fraction of a point off its
    line's baseline, so sorting on the baseline alone would pull it to the
    front: "BCLK to TS Valid" would read "TS BCLK to Valid".
    """
    lines = []
    for t in sorted(tokens, key=lambda t: t[4]):
        if lines and t[4] - lines[-1][0][4] <= 2.0:
            lines[-1].append(t)
        else:
            lines.append([t])
    return [t for line in lines for t in sorted(line, key=lambda t: t[0])]


def read_ac(device, table, page):
    """One AC table, as one record per row of limits."""
    lines = pdftext.lines_of(page)
    h, header, cols, unit_x = header_of(lines)
    labelled = labels_above(lines, h, cols)
    edge = min(x for x, _ in cols) - 14
    num_edge = header[0][1] + 8

    body = []
    for line in lines[h + 1:]:
        text = pdftext.text_of(line)
        if text.startswith(STOP) and not NUM.match(line[0][2]) \
                or "USER'S MANUAL" in text.replace('’', "'"):
            break
        body += line

    # Every baseline in the value columns is a row. Rows are at least 15 pt
    # apart; within one, cells can sit up to 5 pt off each other -
    # specification 20 of Section 11 prints its last dash at the height of
    # its raised footnote marker, and 4a of Appendix A sets its 40 MHz pair
    # a line above the other grades'.
    anchors = []
    for t in sorted((t for t in body if t[0] >= edge), key=lambda t: t[4]):
        if anchors and abs(t[4] - anchors[-1]['y']) <= 6.0:
            anchors[-1]['values'].append(t)
        else:
            anchors.append({'y': t[4], 'values': [t], 'num': '', 'marks': [],
                            'words': []})

    def nearest(y):
        return min(anchors, key=lambda a: abs(a['y'] - y))

    for t in body:
        if t[0] >= edge:
            continue
        row = nearest(t[4])
        if t[0] < num_edge:
            row['numcol'] = row.get('numcol', []) + [t]
        else:
            row['words'].append(t)

    # In the number column, the lowest token is the number and anything set
    # above it is a footnote marker. Which line the number shares with the
    # characteristic varies by appendix - Appendix C sets the number 3 pt
    # above the middle line of its own characteristic, where it looks raised
    # - so neither its height relative to the limits nor relative to its
    # line says anything; its height relative to its own marker does.
    for a in anchors:
        col = a.get('numcol', [])
        if not col:
            continue
        low = max(t[4] for t in col)
        for t in sorted(col, key=lambda t: t[0]):
            if low - t[4] <= 1.5:
                a['num'] += t[2]
            else:
                a['marks'] += [m for m in re.split(r'[,\s]+', t[2]) if m]

    out = []
    for a in anchors:
        num = a['num']
        marks = list(a['marks'])
        if num.endswith('*'):
            num, marks = num[:-1], marks + ['*']
        characteristic = pdftext.text_of(reading_order(a['words']))
        unit = ''
        cells = {}
        for t in a['values']:
            mid = (t[0] + t[1]) / 2
            if abs(mid - unit_x) < 12:
                unit = t[2]
                continue
            j = min(range(len(labelled)), key=lambda k: abs(labelled[k][0] - mid))
            cells[j] = t[2]
        for j in range(0, len(labelled), 2):
            _, _, grade, buf = labelled[j]
            out.append({'device': device, 'table': table, 'pdf_page': page,
                        'printed_page': folio_of(page), 'num': num,
                        'footnotes': ','.join(marks),
                        'characteristic': characteristic, 'grade': grade,
                        'buffer': buf, 'min': cells.get(j, ''),
                        'max': cells.get(j + 1, ''), 'unit': unit})
    return out




# ----------------------------------------------------------- table notes ----
NOTE_COLS = ['device', 'table', 'marker', 'applies_to', 'text']

# Notes that hang off something other than a row. The MC68040's output table
# puts 1 and 2 on its "Large" and "Small" column headings; the appendices put
# the asterisk of their output tables on the table title itself - "(see
# Figures A-5* to A-9)" - and Appendix C's input table puts its asterisk on
# the signal name MDIS inside two characteristics. Nothing in the table says
# which kind a note is, so it is recorded here.
NOTE_TARGETS = {
    ('MC68040', 'output', '1'): 'large-buffer columns',
    ('MC68040', 'output', '2'): 'small-buffer columns',
    ('MC68LC040', 'output', '*'): 'whole table',
    ('MC68EC040', 'output', '*'): 'whole table',
    ('MC68040V/MC68EC040V', 'output', '*'): 'whole table',
    ('MC68040V/MC68EC040V', 'input', '*'): 'MDIS signal in 41c and 42',
}
# "2." opens note 2; "2.5 V" continues the note above, so the full stop has
# to be followed by a space.
NOTE_START = re.compile(r'^(?:NOTES?:\s*)?(\*{1,2}|[0-9]{1,2}\.(?=\s))\s*(\S.*)$')


def read_notes(device, table, page):
    """The notes printed under one AC table.

    They follow the last row and run until the figure that shares the page,
    if any. A note is a number with a full stop, or a run of asterisks; a
    line indented past the marker continues the note above it.
    """
    lines = pdftext.lines_of(page)
    h = header_of(lines)[0]
    out, started, indent = [], False, None
    for line in lines[h + 1:]:
        text = pdftext.text_of(line)
        if "USER'S MANUAL" in text.replace('’', "'") or text.startswith('Figure'):
            break
        if text.startswith(('NOTE', '*')) and not NUM.match(line[0][2]):
            started = True
        if not started:
            continue
        m = NOTE_START.match(text)
        if m and line[0][0] < 110:
            marker = m.group(1).rstrip('.')
            out.append({'device': device, 'table': table, 'marker': marker,
                        'applies_to': NOTE_TARGETS.get((device, table, marker), ''),
                        'text': m.group(2).strip()})
            indent = line[0][0]
        elif text in ('NOTES:', 'NOTE:'):
            continue
        elif out and indent is not None and line[0][0] >= indent - 1 \
                and line[0][0] < 140:
            out[-1]['text'] += ' ' + text
        else:
            break
    return out


# ------------------------------------------------- the tables without grades ----
DC_COLS = ['device', 'table', 'pdf_page', 'printed_page', 'characteristic',
           'symbol', 'min', 'max', 'value', 'unit']


def read_static(device, table, page, labels, after=None):
    """A Characteristic / Symbol / ... table, one record per row of cells.

    The same geometry as the AC tables: each baseline in the cell columns is
    a row, and each fragment of the characteristic goes to the row nearest
    it. labels are the column headings after "Characteristic", as printed;
    after names a line the table comes below, where a page holds two tables
    with the same headings. The maximum ratings tables have a block of prose
    set beside them, starting at a different place on each page; it starts
    with the first word on the header line after the last heading, and
    everything from there rightwards is dropped.
    """
    lines = pdftext.lines_of(page)
    start = 0
    if after:
        start = next(i for i, l in enumerate(lines)
                     if pdftext.text_of(l).startswith(after))
    h = next(i for i in range(start, len(lines))
             if [t[2] for t in lines[i]][:len(labels) + 1]
             == ['Characteristic'] + labels)
    header = lines[h]
    cols = {t[2]: (t[0] + t[1]) / 2 for t in header[1:len(labels) + 1]}
    edge = min(cols.values()) - 14
    beside = header[len(labels) + 1:]
    cut = beside[0][0] - 2 if beside else 999

    body = []
    for line in lines[h + 1:]:
        line = [t for t in line if t[0] < cut]
        if not line:
            continue
        text = pdftext.text_of(line)
        if "USER'S MANUAL" in text.replace('’', "'") or \
                re.match(r'^[0-9A-C]+\.[0-9]', text) or text.startswith(
                    ('*', 'NOTE', 'Table', 'PRELIMINARY')):
            break
        body += line

    anchors = []
    for t in sorted((t for t in body if t[0] >= edge), key=lambda t: t[4]):
        # 6 pt: the appendices set a symbol's subscript up to 5 pt below it
        if anchors and abs(t[4] - anchors[-1]['y']) <= 6.0:
            anchors[-1]['cells'].append(t)
        else:
            anchors.append({'y': t[4], 'cells': [t], 'words': []})
    for t in body:
        if t[0] < edge and anchors:
            min(anchors, key=lambda a: abs(a['y'] - t[4]))['words'].append(t)

    out = []
    for a in anchors:
        cells = {}
        for t in reading_order(a['cells']):
            mid = (t[0] + t[1]) / 2
            k = min(cols, key=lambda c: abs(cols[c] - mid))
            # a symbol's subscript is set apart from it - "V" and "CC"
            joiner = '' if k == 'Symbol' else ' '
            cells[k] = (cells.get(k, '') + joiner + t[2]).strip()
        out.append({'device': device, 'table': table, 'pdf_page': page,
                    'printed_page': folio_of(page),
                    'characteristic': pdftext.text_of(reading_order(a['words'])),
                    'symbol': cells.get('Symbol', ''),
                    'min': cells.get('Min', ''), 'max': cells.get('Max', ''),
                    'value': cells.get('Value', ''),
                    'unit': cells.get('Unit', cells.get('Rating', ''))})
    return out


# -------------------------------------------------------- power dissipation ----
POWER_COLS = ['device', 'pdf_page', 'printed_page', 'condition', 'part_or_mode',
              'grade', 'watts']
MHZ = re.compile(r'^([0-9]+(?:\.[0-9]+)?)$')


def read_power(device, page, heading):
    """The power dissipation table under one heading.

    It comes in two orientations. Section 11 and Appendix C put the speed
    grades across the top and a buffer mode or part number down the side;
    Appendices A and B put the grades down the side and have one column of
    watts. In both, the rows are grouped under a centred line naming the
    conditions - "Worst Case (VCC = 5.25 V, TA = 0°C)" - which is told from a
    row by where it starts: rows start at the left margin or, in the
    one-column form, with a grade.
    """
    lines = pdftext.lines_of(page)
    start = next(i for i, l in enumerate(lines)
                 if pdftext.text_of(l).upper().startswith(heading.upper()))
    out, condition, cols = [], '', []
    for line in lines[start + 1:]:
        text = pdftext.text_of(line)
        if text.startswith('*') or "USER'S MANUAL" in text.replace('’', "'"):
            break
        words = [t[2] for t in line]
        mhz = [i for i, w in enumerate(words)
               if w in ('MHz', 'Mhz') and i and MHZ.match(words[i - 1])]
        if len(mhz) >= 2:
            # a heading carries two grades or more; "20 MHz 3.2" is a row
            cols = [((line[i - 1][0] + line[i][1]) / 2, words[i - 1]) for i in mhz]
            continue
        if words[:1] == ['Frequency'] or words[:2] == ['Buffer', 'Mode']:
            continue
        if cols and line[0][0] < 120:
            label = pdftext.text_of([t for t in line if t[0] < cols[0][0] - 40])
            for t in line:
                if t[0] < cols[0][0] - 40:
                    continue
                if t[2] in ('W',):
                    continue
                grade = min(cols, key=lambda c: abs(c[0] - (t[0] + t[1]) / 2))[1]
                out.append({'device': device, 'pdf_page': page,
                            'printed_page': folio_of(page),
                            'condition': condition, 'part_or_mode': label,
                            'grade': grade, 'watts': t[2].rstrip('W').strip()})
        elif not cols and len(words) == 3 and words[1] in ('MHz', 'Mhz'):
            out.append({'device': device, 'pdf_page': page,
                        'printed_page': folio_of(page), 'condition': condition,
                        'part_or_mode': '', 'grade': words[0],
                        'watts': words[2]})
        else:
            condition = text
    return out


# ------------------------------------------------- the thermal examples ----
THERMAL_COLS = ['table', 'pdf_page', 'printed_page', 'parts', 'mhz', 'airflow',
                'pd_w', 'tj_c', 'theta_jc', 'theta_ja', 'theta_ca',
                'tc_minus_ta', 'tc_c', 'ta_c']

# (table, pages it runs over). Tables 11-2 to 11-6 are worked examples: each
# row is computed from the defined and measured columns with the manual's own
# equations, which is what check-spec-csv.py tests them against.
THERMAL_TABLES = [('11-2', (345, 346)), ('11-3', (346, 347)),
                  ('11-4', (347, 348)), ('11-5', (349, 349)),
                  ('11-6', (350, 350))]

HEADINGS = [('MHz', 'mhz'), ('Airflow', 'airflow'), ('PD', 'pd_w'),
            ('TJ', 'tj_c'), ('θJC', 'theta_jc'), ('θJA', 'theta_ja'),
            ('θCA', 'theta_ca'), ('TC–TA', 'tc_minus_ta'), ('TC', 'tc_c'),
            ('TA', 'ta_c')]
UNITS = ('W', '°C', '°C/W', 'LFM')
GRADE_ROW = re.compile(r'^(20|25|33|40)$')


def read_thermal(table, pages):
    """One of Tables 11-2 to 11-6.

    Each row is one speed grade and one power dissipation. In the tables with
    forced air or a heat sink, the airflow and the junction, case and
    ambient resistances are the same for a block of rows and are printed
    once, on one row of the block; every row here carries them. Rows are
    grouped under a line naming the parts they apply to.
    """
    caption = 'Table %s.' % table
    out, cols, parts, started = [], None, '', False
    for page in range(pages[0], pages[1] + 1):
        for line in pdftext.lines_of(page):
            text = pdftext.text_of(line)
            if text.startswith(caption):
                started = True
                continue
            if not started:
                continue
            if text.startswith(('Table 11-', 'MOTOROLA', '11-')) or \
                    "USER'S MANUAL" in text.replace('\u2019', "'"):
                if text.startswith('Table 11-'):
                    started = False
                break
            words = [t[2] for t in line]
            if words[:1] == ['MHz']:
                cols = []
                joined = [(t[0], t[1], re.sub(r'\s+', '', t[2])) for t in line]
                i = 0
                while i < len(joined):
                    x0, x1, w = joined[i]
                    # Table 11-5's heat-sink column is headed "TC" "–TA",
                    # two tokens, beside a "TC" column of its own
                    if w == 'TC' and i + 1 < len(joined) and \
                            joined[i + 1][2] == '–TA':
                        x1, w = joined[i + 1][1], 'TC–TA'
                        i += 1
                    for label, key in HEADINGS:
                        if w == label:
                            cols.append(((x0 + x1) / 2, key))
                    i += 1
                continue
            if cols is None:
                continue
            if not GRADE_ROW.match(words[0]):
                if not any(re.match(r'^[0-9]', w) for w in words):
                    parts = text
                continue
            row = {'table': table, 'pdf_page': page, 'printed_page': folio_of(page),
                   'parts': parts, 'y': line[0][4]}
            for t in line:
                value = re.sub(r'(°C/W|°C|W|LFM)$', '', t[2]).strip()
                if not value or value in UNITS or not re.match(r'^[–-]?[0-9]', value):
                    continue
                mid = (t[0] + t[1]) / 2
                key = min(cols, key=lambda c: abs(c[0] - mid))[1]
                row[key] = value.replace('–', '-')
            out.append(row)

    # A block is one run of grades - 25, 25, 25, 33, 33, 33 for the MC68040,
    # 20, 25, 33 for the others - and starts again when the grade drops. Its
    # shared values are printed on one of its rows, which one varying from
    # table to table, and are spread over all of them.
    block, prev = 0, None
    for r in out:
        if prev is None or int(r['mhz']) < int(prev['mhz']) or \
                r['parts'] != prev['parts']:
            block += 1
        r['block'] = block
        prev = r
    shared = ('airflow', 'tj_c', 'theta_jc', 'theta_ja', 'theta_ca')
    for r in out:
        for key in shared:
            if not r.get(key):
                same = [h for h in out if h['block'] == r['block'] and h.get(key)]
                if same:
                    r[key] = same[0][key]
    for r in out:
        del r['block']
    for r in out:
        del r['y']
        for k in THERMAL_COLS:
            r.setdefault(k, '')
    return out


# ------------------------------------------------------------- assembly ----
# (device, maximum ratings page, thermal page, DC page, DC heading, power
# page, power heading). Appendix C's DC table follows its JTAG one on a
# different page, so the heading tells them apart.
STATIC = [
    ('MC68040', 329, 329, 330, '11.3', 330, '11.4'),
    ('MC68LC040', 367, 367, 368, 'A.6.3', 368, 'A.6.4'),
    ('MC68EC040', 387, 387, 388, 'B.7.3', 388, 'B.7.4'),
    ('MC68040V/MC68EC040V', 415, 415, 416, 'C.7.3', 416, 'C.7.4'),
]
JTAG = ('MC68040V/MC68EC040V', 413, 'C.6.5')


def write(name, cols, rows):
    with open(os.path.join(HERE, name), 'w', newline='') as f:
        w = csv.DictWriter(f, cols)
        w.writeheader()
        w.writerows(rows)
    print('%-36s %4d rows' % (name + ':', len(rows)))


def main():
    ac, notes = [], []
    for device, _, tables in DEVICES:
        for table, (first, last) in tables.items():
            for page in range(first, last + 1):
                ac += read_ac(device, table, page)
                notes += read_notes(device, table, page)

    static, power = [], []
    for device, maxp, thp, dcp, dch, pwp, pwh in STATIC:
        static += read_static(device, 'maximum-ratings', maxp,
                              ['Symbol', 'Value', 'Unit'])
        static += read_static(device, 'thermal', thp,
                              ['Symbol', 'Value', 'Rating'])
        static += read_static(device, 'dc', dcp,
                              ['Symbol', 'Min', 'Max', 'Unit'], after=dch)
        power += read_power(device, pwp, pwh)
    device, page, heading = JTAG
    static += read_static(device, 'jtag-dc', page,
                          ['Symbol', 'Min', 'Max', 'Unit'], after=heading)

    write('ac-electrical-specifications.csv', AC_COLS, ac)
    write('ac-table-notes.csv', NOTE_COLS, notes)
    write('dc-electrical-specifications.csv', DC_COLS, static)
    write('power-dissipation.csv', POWER_COLS, power)
    thermal = []
    for table, pages in THERMAL_TABLES:
        thermal += read_thermal(table, pages)
    write('thermal-examples.csv', THERMAL_COLS, thermal)


if __name__ == '__main__':
    main()
