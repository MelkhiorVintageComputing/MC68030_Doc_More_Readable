#!/usr/bin/env python3
"""Check the Section 12 CSVs against a second reading of the pages, and the errata.

make-spec-csv.py reads the tables from mutool's character stream, by
position. This reads them again from the tracked part PDF through poppler's
layout mode - a different library and a different way of rebuilding lines -
and compares, so it runs on a fresh clone:

  A. every AC row's printed limits, in grade and pad order, are the last
     values on the row's line in the layout text, the footnote markers set
     solid against the number as the page prints them ("114", "505");
  B. every static and power row's cells appear, in order, on its line;
  C. the limits to design to are monotonic across the speed grades - a
     limit never loosens as the clock gets faster. On the printed values
     this fails once, specification 44a at 66 MHz, which is what erratum S6
     corrects;
  D. every limit that differs from the printed one is accounted for by a
     correction listed in errata-corrections.csv, and every correction
     applied is visible in the AC or power CSV.

If the errata sheet (../MC68060DE.pdf) is present, also:

  E. each correction's value and specification number appear in its
     erratum's own text, and a correction is applied only at the grades the
     erratum names.

Exit status is non-zero only on an unexplained mismatch.
"""
import csv
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PART = os.path.join(HERE, '17-section-12-electrical-and-thermal-characteristics.pdf')
FIRST = 343
ERRATA = os.path.join(os.path.dirname(HERE), 'MC68060DE.pdf')

MACROMAN = str.maketrans({'Ð': '–', 'Ñ': '—', 'Õ': '’', 'Ò': '“', 'Ó': '”',
                          '»': 'x'})
DASHES = ('—', '–')
VALUE = re.compile(r'^(?:[—–]|[0-9]+(?:\.[0-9]+)?|Note)$')


def page(pdf_page):
    p = pdf_page - FIRST + 1
    text = subprocess.run(['pdftotext', '-layout', '-f', str(p), '-l', str(p),
                           PART, '-'], capture_output=True, text=True,
                          check=True).stdout
    return text.translate(MACROMAN).split('\n')


def rows(name):
    with open(os.path.join(HERE, name), newline='') as fh:
        return list(csv.DictReader(fh))


def same(a, b):
    if a in DASHES and b in DASHES:
        return True
    return a == b


def check_ac(problems):
    ac = [r for r in rows('ac-electrical-specifications.csv') if not r['condition']]
    groups = {}
    for r in ac:
        groups.setdefault((r['table'], r['num'], r['characteristic']), []).append(r)
    checked = 0
    for (table, num, characteristic), rs in groups.items():
        lines = page(int(rs[0]['pdf_page']))
        want = [v for r in rs for v in (r['printed_min'], r['printed_max'])]
        marks = rs[0]['footnotes'].replace(',', '')
        if num:
            starts = [i for i, l in enumerate(lines)
                      if l.split() and l.split()[0] in (num, num + marks)]
        else:
            starts = [i for i, l in enumerate(lines)
                      if l.strip().startswith(characteristic)]
        found = None
        for i in starts:
            for line in lines[i:i + 3]:
                words = line.split()
                if not words or words[-1] != rs[0]['unit']:
                    continue
                have = words[-1 - len(want):-1]
                # the minimum frequency prints "0" with note 2 set solid: "02"
                have = [h[:-len(marks)] if marks and not num and h.endswith(marks)
                        and len(h) > len(marks) else h for h in have]
                if len(have) == len(want) and all(VALUE.match(h) for h in have):
                    found = have
                    break
            if found:
                break
        if found is None:
            problems.append('A: %s %s not found on page %s' % (table, num or characteristic,
                                                               rs[0]['pdf_page']))
        elif not all(same(a, b) for a, b in zip(found, want)):
            problems.append('A: %s %s: page %s, CSV %s' % (table, num, found, want))
        else:
            checked += 1
    print('A. %d AC rows read again and matched' % checked)


def check_static(problems):
    n = 0
    for r in rows('dc-electrical-specifications.csv'):
        lines = page(int(r['pdf_page']))
        # poppler reads the Symbol font's letters as the Latin letters in the
        # same slots: θ as q, µ as m
        cells = [c.replace('θ', 'q').replace('µ', 'm')
                 for c in (r['symbol'], r['min'], r['max'], r['value'], r['unit']) if c]
        pattern = r'\s+'.join(re.escape(c).replace(r'\ ', r'\s*') for c in cells)
        pattern = pattern.replace('—', '[—–]')
        if not any(re.search(pattern, l) for l in lines):
            problems.append('B: %s / %s: %s not on page %s'
                            % (r['table'], r['characteristic'][:40], cells, r['pdf_page']))
        else:
            n += 1
    power = rows('power-dissipation.csv')
    lines = page(343)
    modes = []
    for r in power:
        if r['mode'] not in modes:
            modes.append(r['mode'])
    for mode in modes:
        want = [r['printed_value'] for r in power if r['mode'] == mode]
        unit = [r['unit'] for r in power if r['mode'] == mode][0]
        # the values sit on the line above the mode's name
        i = next(i for i, l in enumerate(lines) if l.strip() == mode)
        have = lines[i - 1].split()
        assert have[-1] == unit, (mode, have)
        have = ' '.join(have[:-1]).replace('Note 3', 'Note_3').split()
        have = [h.replace('_', ' ') for h in have]
        if have != want:
            problems.append('B: power, %s: page %s, CSV %s' % (mode, have, want))
        else:
            n += 1
    print('B. %d static rows and power modes read again and matched' % n)


def check_monotonic(problems):
    """A limit never loosens as the clock gets faster: delays, setups and
    holds shrink or stay; nothing grows."""
    ac = [r for r in rows('ac-electrical-specifications.csv')
          if r['table'] != 'clock' or r['num'] not in ('', '4')]
    series = {}
    for r in ac:
        key = (r['table'], r['num'], r['pad'], r['condition'])
        series.setdefault(key, []).append(r)
    printed_faults, faults = [], []
    for key, rs in series.items():
        for field in ('min', 'max'):
            for prefix, out in (('printed_', printed_faults), ('', faults)):
                vals = [float(r[prefix + field]) for r in rs
                        if r[prefix + field] not in DASHES + ('',)]
                if any(b > a for a, b in zip(vals, vals[1:])):
                    out.append('%s %s %s %s: %s' % (key[0], key[1], key[2],
                                                    field, vals))
    for f in faults:
        problems.append('C: limit loosens with frequency after the errata: ' + f)
    print('C. limits monotonic across grades; printed exceptions: %s'
          % ('; '.join(printed_faults) or 'none'))
    if printed_faults != ['input 44a  min: [2.0, 1.0, 2.0]']:
        problems.append('C: printed exceptions changed: %s' % printed_faults)


def check_accounted(problems):
    ac = rows('ac-electrical-specifications.csv')
    power = rows('power-dissipation.csv')
    corr = rows('errata-corrections.csv')
    applied = {(c['table'], c['num'], c['grade'], c['pad'], c['condition'], c['field'])
               for c in corr if c['status'] in ('applied', 'added')}
    n = 0
    for r in ac:
        for field in ('min', 'max'):
            changed = r[field] != r['printed_' + field]
            key = (r['table'], r['num'], r['grade'], r['pad'], r['condition'], field)
            if changed != (key in applied):
                problems.append('D: %s %s %s %s %s: printed %r, used %r, '
                                'correction listed: %s' % (r['table'], r['num'],
                                                           r['grade'], r['pad'], field,
                                                           r['printed_' + field],
                                                           r[field], key in applied))
            elif changed:
                n += 1
                if not r['errata']:
                    problems.append('D: %s %s changed with no erratum named'
                                    % (r['table'], r['num']))
    for r in power:
        if (r['value'] != r['printed_value']) != bool(r['errata']):
            problems.append('D: power %s %s %s' % (r['device'], r['grade'], r['mode']))
        n += r['value'] != r['printed_value']
    for c in corr:
        if c['status'] == 'already printed' and c['printed'] != c['erratum_value'] \
                and float(c['printed']) != float(c['erratum_value']):
            problems.append('D: %s %s: "already printed" but %s != %s'
                            % (c['erratum'], c['num'], c['printed'], c['erratum_value']))
        if c['status'] == 'superseded' and c['value_used'] != c['printed']:
            problems.append('D: %s %s: superseded but not the printed value'
                            % (c['erratum'], c['num']))
        if c['status'] in ('applied', 'added') and c['value_used'] != c['erratum_value']:
            problems.append('D: %s %s: applied but %s used'
                            % (c['erratum'], c['num'], c['value_used']))
    print('D. %d changed limits, each accounted for by a listed correction' % n)


def check_errata_text(problems):
    if not os.path.exists(ERRATA):
        print('E. skipped: %s not present' % ERRATA)
        return
    text = subprocess.run(['pdftotext', ERRATA, '-'], capture_output=True,
                          text=True, check=True).stdout
    text = re.sub(r'\s+', ' ', text)
    items = {}
    for m in re.finditer(r'(?:(?<=\s)|^)([PSH]\d{1,2}[ab]?)\s*-\s*(.*?)(?=\s[IFEHJPGS]\d{1,2}[ab]?\s*-\s|'
                         r'\s060 Errata Change History|$)', text):
        items.setdefault(m.group(1), m.group(2))
    n = 0
    for c in rows('errata-corrections.csv'):
        body = items.get(c['erratum'], '')
        value = c['erratum_value']
        if not re.search(r'(?<![\d.])%s(?![\d])' % re.escape(value), body):
            problems.append('E: %s does not state %s' % (c['erratum'], value))
            continue
        if c['num'] and not re.search(r'\b%s\b' % re.escape(c['num']), body):
            problems.append('E: %s does not name spec %s' % (c['erratum'], c['num']))
            continue
        grades = re.findall(r'(\d\d)\s*MHz', body)
        if grades and c['grade'] and c['grade'] not in grades:
            problems.append('E: %s names %s MHz, applied at %s'
                            % (c['erratum'], grades, c['grade']))
            continue
        n += 1
    print('E. %d corrections found in the words of their errata' % n)


def main():
    problems = []
    check_ac(problems)
    check_static(problems)
    check_monotonic(problems)
    check_accounted(problems)
    check_errata_text(problems)
    for p in problems:
        print('MISMATCH', p)
    print('%d unexplained mismatches' % len(problems))
    return 1 if problems else 0


if __name__ == '__main__':
    sys.exit(main())
