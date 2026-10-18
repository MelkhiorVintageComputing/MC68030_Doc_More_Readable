#!/usr/bin/env python3
"""Cross-check the electrical specification CSVs against a second reading.

make-spec-csv.py builds its tables out of mutool's character stream and puts
each fragment of text back in its row by geometry. This re-reads the same
pages with poppler's layout-preserving extraction instead - a different
library taking a different route - and compares. Every row's limits must
turn up in poppler's text, in the order the CSV gives them, on the line that
carries that row or within two lines of it.

It also reports, without failing on:

  * places where a faster speed grade has a looser limit than a slower one;
  * footnote markers used by a row but not defined under its table, and
    notes defined but referenced by no row.

Usage:  python3 check-spec-csv.py

Exits non-zero only when a row cannot be found.
"""
import collections
import csv
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), 'MC68040UM.pdf')

NUMBER = re.compile(r'-?\d+(?:\.\d+)?')


def numbers(text):
    """Every number in a piece of text, with the minus signs regularised."""
    return NUMBER.findall(text.replace('–', '-').replace('−', '-'))


def as_number(value):
    got = numbers(value)
    return got[0] if len(got) == 1 and value.strip() not in ('', '—') else None


def subsequence(want, have):
    it = iter(have)
    return all(any(h == w for h in it) for w in want)


def pages():
    out = subprocess.run(['pdftotext', '-layout', SRC, '-'],
                         capture_output=True, text=True, check=True).stdout
    return out.split('\f')


def rows(name):
    with open(os.path.join(HERE, name)) as f:
        return list(csv.DictReader(f))


def find(page_text, want):
    lines = page_text.split('\n')
    for i in range(len(lines)):
        for span in (1, 2, 3):
            if subsequence(want, numbers(' '.join(lines[i:i + span]))):
                return True
    return False


def check_ac(book):
    data = rows('ac-electrical-specifications.csv')
    groups = collections.OrderedDict()
    for r in data:
        key = (r['device'], r['table'], r['num'], r['characteristic'])
        groups.setdefault(key, []).append(r)
    ok, bad = 0, []
    for key, rs in groups.items():
        want = [as_number(v) for r in rs for v in (r['min'], r['max'])]
        want = [v for v in want if v is not None]
        if not want or find(book[int(rs[0]['pdf_page']) - 1], want):
            ok += 1
        else:
            bad.append(key)
    print('AC: %d of %d specifications corroborated by poppler, %d unexplained'
          % (ok, len(groups), len(bad)))
    for device, table, num, what in bad:
        print('   UNEXPLAINED  %-20s %-7s %-4s %s' % (device, table, num, what[:50]))
    return bad


def check_static(book):
    bad = []
    for name, cells, key in (
            ('dc-electrical-specifications.csv', ('min', 'max', 'value'),
             'characteristic'),
            ('power-dissipation.csv', ('watts',), 'part_or_mode')):
        data = rows(name)
        ok, miss = 0, []
        for r in data:
            want = [as_number(r[c]) for c in cells]
            want = [v for v in want if v is not None]
            if not want or find(book[int(r['pdf_page']) - 1], want):
                ok += 1
            else:
                miss.append(r)
        print('%-36s %d of %d rows corroborated' % (name + ':', ok, len(data)))
        for r in miss:
            print('   UNEXPLAINED  %s | %s' % (r['device'], r[key][:60]))
        bad += miss
    return bad


def grade_value(grade):
    return float(grade.split('–')[-1])


def check_grade_order():
    """A faster part should not need a looser maximum."""
    data = rows('ac-electrical-specifications.csv')
    groups = collections.OrderedDict()
    for r in data:
        if r['unit'] != 'ns':
            continue
        key = (r['device'], r['table'], r['num'], r['buffer'])
        groups.setdefault(key, []).append(r)
    flags = []
    for key, rs in groups.items():
        seq = [(grade_value(r['grade']), r['max']) for r in rs]
        seq = [(g, float(v)) for g, v in sorted(seq)
               if re.fullmatch(r'\d+(?:\.\d+)?', v)]
        for (g1, v1), (g2, v2) in zip(seq, seq[1:]):
            if v2 > v1:
                flags.append((key, g1, g2, v1, v2))
    print('grade ordering: %d places where a faster grade has the looser maximum'
          % len(flags))
    for (device, table, num, buf), g1, g2, v1, v2 in flags:
        print('   grade order  %-20s %-6s %-4s %-5s %g -> %g MHz   %g -> %g'
              % (device, table, num, buf, g1, g2, v1, v2))


def check_notes():
    data = rows('ac-electrical-specifications.csv')
    notes = rows('ac-table-notes.csv')
    defined = collections.defaultdict(set)
    used = collections.defaultdict(set)
    for n in notes:
        if not n['applies_to']:          # a column or title note, not a row's
            defined[(n['device'], n['table'])].add(n['marker'])
    elsewhere = {(n['device'], n['table'], n['marker']) for n in notes
                 if n['applies_to']}
    for r in data:
        for m in r['footnotes'].split(','):
            if m and (r['device'], r['table'], m) not in elsewhere:
                used[(r['device'], r['table'])].add(m)
    dangling, orphan = [], []
    for key in sorted(set(defined) | set(used)):
        dangling += [(key, m) for m in sorted(used[key] - defined[key])]
        orphan += [(key, m) for m in sorted(defined[key] - used[key])]
    print('footnotes: %d markers used but not defined, %d notes defined but '
          'referenced by no row' % (len(dangling), len(orphan)))
    for (device, table), m in dangling:
        print('   dangling     %-20s %-6s %s' % (device, table, m))
    for (device, table), m in orphan:
        print('   unreferenced %-20s %-6s %s' % (device, table, m))


def check_named():
    """A note that names specifications should be marked on exactly those.

    Three of the MC68040's output notes say which specifications they
    concern - "Timing specifications 18 and 19 ... Specifications 28 and 29"
    - so the rows that carry each marker can be compared with the numbers
    its own text gives.
    """
    data = rows('ac-electrical-specifications.csv')
    notes = rows('ac-table-notes.csv')
    found = 0
    for n in notes:
        named = set(re.findall(r'\b(\d{1,2})\b',
                               ' '.join(re.findall(r'[Ss]pecifications?\s+([\d,\sand]+)',
                                                   n['text']))))
        if not named or n['applies_to']:
            continue
        marked = {r['num'] for r in data if r['device'] == n['device']
                  and r['table'] == n['table']
                  and n['marker'] in r['footnotes'].split(',')}
        if named != marked:
            found += 1
            print('   note %s of %s %s names %s; it is marked on %s'
                  % (n['marker'], n['device'], n['table'],
                     ', '.join(sorted(named, key=int)),
                     ', '.join(sorted(marked, key=int))))
    print('named specifications: %d notes whose markers disagree with their text'
          % found)


def check_thermal_arithmetic():
    """Redo every row of Tables 11-2 to 11-6 from its own inputs.

    The tables are worked examples of the section's equations,
        TC = TJ - PD x thetaJC        TA = TJ - PD x thetaJA
    and, for Table 11-5, where the heat sink is specified by the temperature
    difference it holds rather than by a resistance, TA = TC - (TC - TA).
    A printed result passes when it agrees with the computed one to the
    precision it is printed to, give or take a twentieth of a degree for the
    rounding of the inputs. The manual's errors are reported, not failed on.
    """
    data = rows('thermal-examples.csv')
    bad = []
    for r in data:
        f = {k: float(v) for k, v in r.items()
             if k not in ('table', 'parts', 'printed_page') and v not in ('',)
             and re.fullmatch(r'-?\d+(?:\.\d+)?', v)}
        checks = []
        if {'tj_c', 'pd_w', 'theta_jc', 'tc_c'} <= set(f):
            checks.append(('TC', r['tc_c'], f['tj_c'] - f['pd_w'] * f['theta_jc']))
        if {'tj_c', 'pd_w', 'theta_ja', 'ta_c'} <= set(f):
            checks.append(('TA', r['ta_c'], f['tj_c'] - f['pd_w'] * f['theta_ja']))
        elif {'tc_c', 'tc_minus_ta', 'ta_c'} <= set(f):
            checks.append(('TA', r['ta_c'], f['tc_c'] - f['tc_minus_ta']))
        for what, printed, computed in checks:
            places = len(printed.split('.')[1]) if '.' in printed else 0
            if abs(float(printed) - computed) > max(0.5 * 10 ** -places, 0.05) + 1e-9:
                bad.append((r, what, printed, computed))
    print('thermal arithmetic: %d results recomputed from their own rows, %d disagree'
          % (sum(1 for r in data for k in ('tc_c', 'ta_c') if r[k]), len(bad)))
    for r, what, printed, computed in bad:
        print('   Table %-5s %-24s %s MHz %4s LFM %5s W  %s printed %-7s computes to %.2f'
              % (r['table'], r['parts'][:24], r['mhz'], r['airflow'] or '-',
                 r['pd_w'], what, printed, computed))


def main():
    book = pages()
    bad = check_ac(book)
    bad += check_static(book)
    check_grade_order()
    check_notes()
    check_named()
    check_thermal_arithmetic()
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
