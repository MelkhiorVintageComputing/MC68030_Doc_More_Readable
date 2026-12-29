#!/usr/bin/env python3
"""Cross-check the Section 12 CSVs against the source and against themselves.

The values in the CSVs were read from page images.  This script looks for
reasons to distrust them, from independent directions:

  A. the PDF's own text layer.  Positional comparison is meaningless - the
     OCR drops em dashes and reads 0 as 'o' - but the *order* of the numerals
     it recovers is reliable, so each row's limits and figure references are
     required to appear, in order, as a subsequence of the numbers on the
     line(s) that carry the row's specification number.

  B. Table 12-1, the manual's own index of the AC table by signal.  Every
     number it cites must exist, and every signal named in a row's
     characteristic should list that row.  This is a second, independent
     statement of which specifications exist and what they constrain.

  C. internal consistency: min <= max in every column, the clock table's
     frequencies against its cycle times and pulse widths, and how limits
     move across the three speed grades.

  D. the notes: every superscript marker must be defined, every note should
     be used, and every mode in the Mode column must be one that note b
     defines.

  E. the figures.  The "Figure Ref." column says which figure marks each
     specification; the callouts printed on Figures 12-2 to 12-11 were read
     separately, off the foldouts, into make-figure-svg.py.  The two must
     name the same specifications figure by figure.

Known source defects are listed by name with the reason; the exit status is
non-zero only for a mismatch nobody has explained.

Usage: python3 check-spec-csv.py [path/to/MC68851_PMMU_Users_Manual_3ed_1988.pdf]
"""
import csv, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_PDF = os.path.join(os.path.dirname(HERE), 'MC68851_PMMU_Users_Manual_3ed_1988.pdf')
GRADES = [('RC12', 'f12'), ('RC16', 'f16'), ('RC20', 'f20')]
VALUE_COLS = ['%s_%s' % (k, m) for _, k in GRADES for m in ('min', 'max')]

# ---- A: rows whose numbers the text layer does not carry intact -----------
TEXT_LAYER_LOST = {
    '95':   'the text layer drops the RC16 maximum (45, note s)',
    '110':  'the text layer drops all three maxima (20, 15, 10, each with note r)',
    '115':  'the text layer drops the RC12 and RC16 maxima (35, 25, note e)',
    '116':  'the text layer drops the RC12 and RC16 maxima (35, 25, note e)',
    '121':  'the text layer drops all three minima (0.5, note f)',
    '124A': 'the text layer drops the RC12 minimum (0.5, note v)',
    '124B': 'the text layer drops the RC12 limits (0.5, 1.5, note v)',
}

# ---- B: Table 12-1 against the characteristics ----------------------------
# which words of a characteristic name which Table 12-1 signal
SIGNAL_WORDS = [
    (r'\bLogical Address\b', 'LA8-LA31'),
    (r'\bPhysical Address\b', 'PA8-PA31'),
    (r'\bShared Address\b', 'A0-A7'),
    (r'\bFC\b', 'FC0-FC3'),
    (r'\bData(?:-In|-Out| Bus| Valid| Invalid| High)', 'D0-D31'),
    (r'\bMode Select Data\b', 'D0-D31'),
    (r'\bSize\b', 'SIZ0-SIZ1'),
    (r'\bCLI\b', 'CLI'),
    (r'\bASYNCH?\b', 'ASYNC'),
    (r'\bRMC\b(?! Not Asserted)', 'RMC'),
    (r'\bLAS\b', 'LAS'),
    (r'\bPAS\b', 'PAS'),
    (r'\bDS\b', 'DS'),
    (r'\bR/W\b', 'R/W'),
    (r'\bDSACK[xy]?\b', 'DSACK0-DSACK1'),
    (r'\bDBDIS\b', 'DBDIS'),
    (r'\bBERR\b', 'BERR'),
    (r'\bHALT\b', 'HALT'),
    (r'\bRESET\b', 'RESET'),
    (r'\bPBR\b', 'PBR'),
    (r'\bPBG\b', 'PBG'),
    (r'\bPBGACK\b', 'PBGACK'),
    (r'\bLBRI\b', 'LBRI'),
    (r'\bLBRO\b', 'LBRO'),
    (r'\bLBGI\b', 'LBGI'),
    (r'\bLBGO\b', 'LBGO'),
    (r'\bLBGACK\b', 'LBGACK'),
]

# Table 12-1 cites these numbers, which the AC table does not have.
REF_UNKNOWN = {
    '19': 'R/W row; there is no specification 19 - the R/W row omits 18 (Clock High '
          'to R/W High), so 19 is very likely 18 misprinted',
}

# A signal named in the characteristic whose Table 12-1 row omits the
# specification.  Each was looked at; the reasons are the source's, not ours.
REF_OMITS = {
    ('18', 'R/W'): 'see 19 above',
}

# Signals Table 12-1 lists for a specification whose characteristic does not
# name them.  The asynchronous inputs under 47A are the obvious case: 47A is
# the setup time of *every* asynchronous input, so the table lists it under
# each of them while the characteristic names none.
# Index entries filed under the wrong signal: the specification the index
# needs exists, under a neighbouring number or signal.
REF_MISFILED = {
    ('9B', 'PAS'): '9B is "Clock Transition to DS Asserted"; it is listed under PAS and '
                   'not under DS, where 9 (the PAS one) is listed under PAS',
    ('12A', 'PAS'): '12A is "Clock Low to DS Negated"; listed under PAS, not under DS',
    ('116', 'CLI'): '116 is "Clock Transition ... to PAS Asserted"; 116A, "Clock Low to CLI '
                    'Asserted", is cited nowhere - the CLI row should read 116A',
    ('109B', 'DS'): '109B is "LAS Negated to Data High Impedance"; listed under DS, not '
                    'under LAS',
}

REF_EXTRA_OK = {
    '47A': 'the asynchronous input setup time applies to every asynchronous input',
    '43': 'note j extends 43 to A0-A7, FC0-FC3, SIZ0-SIZ1 and RMC',
    '13': 'note u extends 13 to A0-A7, FC0-FC3 and SIZ0-SIZ1',
}

# ---- C: limits that do not tighten with speed -----------------------------
MIN_ABOVE_MAX = {
    '21': 'RC20 prints max 0 against min 10',
    '83': 'RC20 prints max 0 against min 2',
}

# ---- D: notes and modes ---------------------------------------------------
NOTE_UNUSED = {'q': 'defined ("reduced to 5 nanoseconds if CLI and PAS have equal '
                    'loading") but no row carries the marker'}
MODES_DEFINED = {'X', 'T', 'M', 'MS', 'MA', 'MX', 'O'}
MODE_UNDEFINED = {
    'OS': 'note b defines O, MS and MA but not OS/OA; by analogy, register access by a '
          'synchronous/asynchronous master',
    'OA': 'as OS',
}

# the scan's usual letter-for-digit substitutions
FIX = str.maketrans({'O': '0', 'o': '0', 'l': '1', 'I': '1', '|': '1', 'S': '5'})


def nums(s):
    return re.findall(r'-?\d*\.?\d+', s.translate(FIX))


def same(a, b):
    """Numerically equal, ignoring sign: ".5" is 0.5, and the OCR drops minus signs."""
    return abs(abs(float(a)) - abs(float(b))) < 1e-9


def subseq(need, hay):
    it = iter(hay)
    return all(any(same(h, n) for h in it) for n in need)


def ocr_forms(value, note):
    """The ways a value with a superscript note letter comes back from the OCR."""
    forms = {value}
    if note == 'g':
        forms.add(value + '9')                   # "1.5^g" -> "1.59"
    return forms


def text_pages(pdf, first, last):
    out = subprocess.run(['pdftotext', '-layout', '-f', str(first), '-l', str(last),
                          pdf, '-'], capture_output=True, text=True).stdout
    return [[l for l in p.split('\n') if l.strip()] for p in out.split('\f')]


def check_text_layer(pdf, rows):
    print('=== A. text-layer corroboration')
    pages = dict(zip(range(247, 253), text_pages(pdf, 247, 252)))
    ok = known = miss = 0
    for r in rows:
        notes = dict(x.split('=') for x in r['value_notes'].split())
        want = [(r[c], notes.get(c, '')) for c in VALUE_COLS if r[c]]
        want += [(f.strip(), '') for f in r['figures'].split(',') if r['table'] == 'bus']
        lines = pages[int(r['pdf_page'])]
        hit = False
        for i in range(len(lines)):
            for j in (1, 2, 3):
                hay = nums(' '.join(lines[i:i + j]))
                # every combination of OCR forms must fit as a subsequence;
                # in practice only "g" doubles the forms, so expand greedily
                need = []
                for v, n in want:
                    f = [x for x in ocr_forms(v, n) if x in hay]
                    need.append(f[0] if f else v)
                if subseq(need, hay):
                    hit = True
                    break
            if hit:
                break
        if hit:
            ok += 1
        elif r['num'] in TEXT_LAYER_LOST:
            known += 1
            print('  by eye    %-5s %s' % (r['num'], TEXT_LAYER_LOST[r['num']]))
        else:
            miss += 1
            print('  NO MATCH  %-5s %-50s %s' % (r['num'] or '-', r['characteristic'][:50],
                                                 ' '.join(v for v, _ in want)))
    print('  %d of %d rows corroborated, %d verified by eye, %d unexplained'
          % (ok, len(rows), known, miss))
    return miss


def check_reference(rows, ref):
    print('\n=== B. Table 12-1 against the AC table')
    nums_ac = {r['num'] for r in rows if r['table'] == 'bus'}
    for r in rows:
        if r['table'] == 'clock':
            nums_ac |= {n.strip() for n in r['num'].split(',') if n.strip()}
    listed = {}
    bad = 0
    for x in ref:
        if x['specifications'] == 'DC Only':
            continue
        for n in [s.strip() for s in x['specifications'].split(',')]:
            listed.setdefault(n, set()).add(x['signal_name'])
            if n not in nums_ac:
                if n in REF_UNKNOWN:
                    print('  known     %s cites %s: %s' % (x['signal_name'], n, REF_UNKNOWN[n]))
                else:
                    bad += 1
                    print('  UNKNOWN   %s cites %s' % (x['signal_name'], n))
    unlisted = sorted(nums_ac - set(listed), key=lambda s: (int(re.match(r'\d+', s).group()), s))
    print('  %d specification numbers cited, %d exist; %d AC numbers cited nowhere: %s'
          % (len(listed), len(set(listed) & nums_ac), len(unlisted), ', '.join(unlisted)))

    omits, extra = [], []
    for r in rows:
        if r['table'] != 'bus':
            continue
        named = {sig for pat, sig in SIGNAL_WORDS if re.search(pat, r['characteristic'])}
        got = listed.get(r['num'], set())
        for sig in sorted(named - got):
            omits.append((r['num'], sig))
        if r['num'] not in REF_EXTRA_OK:
            for sig in sorted(got - named):
                extra.append((r['num'], sig))
    for n, sig in omits:
        tag = 'known' if (n, sig) in REF_OMITS else 'omits'
        print('  %-9s %-5s names %-13s but Table 12-1 does not list it there%s'
              % (tag, n, sig, ': ' + REF_OMITS[(n, sig)] if tag == 'known' else ''))
    for n, sig in extra:
        if (n, sig) in REF_MISFILED:
            print('  misfiled  %-5s under %s: %s' % (n, sig, REF_MISFILED[(n, sig)]))
        else:
            bad += 1
            print('  EXTRA     %-5s listed under %-13s which its characteristic does not name'
                  % (n, sig))
    print('  %d signal mentions not indexed (%d explained), %d index entries beyond the '
          'characteristic, all misfilings' % (len(omits), sum(1 for o in omits if o in REF_OMITS),
                                              len(extra)))
    # these are reported for reading, not counted as failures: the index is
    # the manual's own, and an omission there is a fact about the manual
    return bad


def check_consistency(rows):
    print('\n=== C. internal consistency')
    bad = 0
    for r in rows:
        for _, k in GRADES:
            lo, hi = r[k + '_min'], r[k + '_max']
            if lo and hi and float(lo) > float(hi):
                if r['num'] in MIN_ABOVE_MAX:
                    print('  known     %-5s min > max: %s' % (r['num'], MIN_ABOVE_MAX[r['num']]))
                else:
                    bad += 1
                    print('  MIN>MAX   %-5s %s %s > %s' % (r['num'], k, lo, hi))

    clock = {r['num']: r for r in rows if r['table'] == 'clock'}
    for g, k in GRADES:
        f = clock['']
        cyc, pw = clock['1'], clock['2, 3']
        fmin, fmax = float(f[k + '_min']), float(f[k + '_max'])
        cmin, cmax = float(cyc[k + '_min']), float(cyc[k + '_max'])
        pmin, pmax = float(pw[k + '_min']), float(pw[k + '_max'])
        checks = [('1/fmax = min cycle', abs(1000 / fmax - cmin) < 0.5),
                  ('1/fmin = max cycle', abs(1000 / fmin - cmax) < 0.5),
                  ('2 x min pulse <= min cycle', 2 * pmin <= cmin),
                  ('min + max pulse <= max cycle', pmin + pmax <= cmax)]
        for what, good in checks:
            if not good:
                bad += 1
                print('  CLOCK     %s: %s fails' % (g, what))
    print('  clock table: frequency, cycle time and pulse width agree at all three grades'
          if not bad else '')

    rising = []
    for r in rows:
        if r['table'] != 'bus':
            continue
        for what in ('min', 'max'):
            seq = [(g, r['%s_%s' % (k, what)]) for g, k in GRADES]
            seq = [(g, float(v)) for g, v in seq if v]
            for (ga, a), (gb, b) in zip(seq, seq[1:]):
                if b > a and not (r['num'] in MIN_ABOVE_MAX and what == 'max'):
                    rising.append('%s %s %g -> %g (%s -> %s)' % (r['num'], what, a, b, ga, gb))
    print('  %d limit(s) rise with frequency%s' % (len(rising), ':' if rising else ''))
    for x in rising:
        neg = x.split()[2].startswith('-')
        print('    %s%s' % (x, '  - a skew window narrowing around zero' if neg else ''))
    return bad


def check_notes(rows, notes):
    print('\n=== D. notes and modes')
    defined = {n['marker'] for n in notes}
    used = set()
    bad = 0
    for r in rows:
        markers = [r['num_note'], r['mode_note']]
        markers += [x.split('=')[1] for x in r['value_notes'].split()]
        markers += re.findall(r'\(see Note ([a-z])\)', r['characteristic'])
        for m in filter(None, markers):
            used.add(m)
            if m not in defined:
                bad += 1
                print('  UNDEFINED marker %s on %s' % (m, r['num']))
    letters = [chr(c) for c in range(ord('a'), ord(max(defined)) + 1)]
    gaps = [c for c in letters if c not in defined]
    print('  %d notes defined (a-%s), %d markers used; letters skipped: %s'
          % (len(defined), max(defined), len(used), ', '.join(gaps) or 'none'))
    for m in sorted(defined - used):
        if m in NOTE_UNUSED:
            print('  known     note %s unused: %s' % (m, NOTE_UNUSED[m]))
        else:
            bad += 1
            print('  UNUSED    note %s' % m)

    modes = set()
    for r in rows:
        if r['mode']:
            modes |= set(r['mode'].split('/'))
    for m in sorted(modes - MODES_DEFINED):
        if m in MODE_UNDEFINED:
            print('  known     mode %s undefined: %s' % (m, MODE_UNDEFINED[m]))
        else:
            bad += 1
            print('  UNDEFINED mode %s' % m)
    unused = MODES_DEFINED - modes
    print('  modes used: %s; defined by note b but never used: %s'
          % (', '.join(sorted(modes)), ', '.join(sorted(unused)) or 'none'))
    return bad


FIGURE_ONLY = {   # (figure, callout) drawn but not cited for that figure
    ('5', '120A'): 'drawn on Figure 12-5, which is synchronous; the tables cite it for 12-7, '
                   'which draws 120B',
    ('6', '84'): 'drawn on Figure 12-6 as on 12-5, and worded for it ("Logical Master '
                 'Relinquish and Retry"); the tables cite it for 12-5 only',
    ('7', '47C'): 'printed on Figure 12-7; no row 47C exists in either AC table',
    ('9', '40B'): 'drawn on Figure 12-9; the tables cite 40B for 12-4 only and 41B for 12-9',
}
TABLE_ONLY = {    # (figure, specification) cited for that figure but not drawn on it
    ('7', '120A'): 'Figure 12-7 draws 120B; 120A is on 12-5',
    ('9', '41B'): 'Figure 12-9 draws 40B in its place',
}


def check_figures(rows):
    print('\n=== E. figure callouts against the Figure Ref. column')
    bad = 0
    nums = lambda r: [n.strip() for n in r['num'].split(',') if n.strip()]
    for fig in range(2, 12):
        f = str(fig)
        svg = [n for n in os.listdir(HERE) if n.startswith('figure-12-%02d-' % fig)
               and n.endswith('.svg')]
        if not svg:
            print('  MISSING   no SVG for Figure 12-%s (run make-figure-svg.py)' % f)
            bad += 1
            continue
        drawn = set(re.findall(r'<text class="num"[^>]*>([^<]+)</text>',
                               open(os.path.join(HERE, svg[0])).read()))
        cited = {n for r in rows if f in [x.strip() for x in r['figures'].split(',')]
                 for n in nums(r)}
        for n in sorted(drawn - cited):
            if (f, n) in FIGURE_ONLY:
                print('  known     12-%-3s %-5s %s' % (f, n, FIGURE_ONLY[(f, n)]))
            else:
                print('  DRAWN     12-%-3s %-5s on the figure, not cited for it' % (f, n))
                bad += 1
        for n in sorted(cited - drawn):
            if (f, n) in TABLE_ONLY:
                print('  known     12-%-3s %-5s %s' % (f, n, TABLE_ONLY[(f, n)]))
            else:
                print('  CITED     12-%-3s %-5s cited for the figure, not on it' % (f, n))
                bad += 1
        print('  12-%-3s %2d callouts, %2d cited, %2d in both' % (f, len(drawn), len(cited),
                                                               len(drawn & cited)))
    return bad


def main():
    pdf = sys.argv[1] if len(sys.argv) > 1 else DEFAULT_PDF
    load = lambda n: list(csv.DictReader(open(os.path.join(HERE, n))))
    rows = load('ac-electrical-specifications.csv')
    bad = check_text_layer(pdf, rows)
    bad += check_reference(rows, load('table-12-1-reference-summary.csv'))
    bad += check_consistency(rows)
    bad += check_notes(rows, load('ac-table-notes.csv'))
    bad += check_figures(rows)
    print('\n%s' % ('0 unexplained' if not bad else '%d UNEXPLAINED' % bad))
    return 1 if bad else 0


if __name__ == '__main__':
    if len(sys.argv) < 2 and not os.path.exists(DEFAULT_PDF):
        sys.exit('%s not found - see the root README for how to identify it' % DEFAULT_PDF)
    sys.exit(main())
