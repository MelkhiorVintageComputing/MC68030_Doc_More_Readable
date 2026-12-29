#!/usr/bin/env python3
"""Write one markdown page per M68060 timing figure, Figures 12-1 to 12-8.

Each page puts the redrawn figure beside the limits of every specification
it marks, from ac-electrical-specifications.csv - which carries the errata
sheet's corrections. A limit the errata change is shown as corrected, in
bold and linked to the erratum, and every erratum touching a row on the page
is listed under its table with what the manual prints and why the value
shown was chosen.

Which rows a figure marks is listed by hand below, because the figures
number some callouts by stem: "22" on Figure 12-3 is the setup time of
TA, TEA, TCI, TBI and TRA together, 22a to 22e in the table. Every callout
printed on each figure is accounted for.
"""
import collections
import csv
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))

# (slug, title, PDF page, printed page, specifications)
FIGURES = [
    ('figure-12-01-clock-input-timing', 'Clock Input Timing Diagram', 345, '12-3',
     ['1', '2', '3', '4a', '4b', '55', '56']),
    ('figure-12-02-reset-configuration-timing', 'Reset Configuration Timing', 348,
     '12-6', ['51', '53', '54']),
    ('figure-12-03-read-write-timing', 'Read/Write Timing', 349, '12-7',
     ['11', '12', '13', '14', '15', '16', '17', '18', '19', '21', '22a', '22b', '22c',
      '22d', '22e', '23', '24', '25', '57', '58', '60']),
    ('figure-12-04-bus-arbitration-timing', 'Bus Arbitration Timing', 350, '12-8',
     ['11a', '12', '13', '14', '19', '21', '38', '39', '40a', '41b', '42b', '60']),
    ('figure-12-05-bus-arbitration-timing-continued',
     'Bus Arbitration Timing (Continued)', 351, '12-9',
     ['11a', '12', '13', '19', '21', '38', '40', '41b', '41f', '42b', '42f', '57', '58',
      '59', '60', '61', '62', '63']),
    ('figure-12-06-cla-timing', 'CLA Timing', 352, '12-10',
     ['11', '12', '13', '14', '60', '64', '65']),
    ('figure-12-07-snoop-timing', 'Snoop Timing', 353, '12-11',
     ['44a', '44c', '44e', '45a', '45c', '45e', '46', '47']),
    ('figure-12-08-other-signals-timing', 'Other Signals Timing', 354, '12-12',
     ['12', '41a', '41c', '41d', '41e', '42a', '42c', '42d', '42e', '49', '50', '51',
      '52']),
]

ATTRIBUTES = ("The figure's note: \"Address and attributes refer to the following "
              "signals: A31–A0, SIZ1, SIZ0, R/W, TT1, TT0, TM2–TM0, TLN1, TLN0, UPA1, "
              "UPA0, CIOUT, BS3–BS0\".")
HANDOVER = ("The figure's note 1, on the bracket under the second and third "
            "reference edges: \"For illustrative purposes, a bus mastership hand-over "
            "is shown after a locked bus cycle sequence which adds one extra clock "
            "period between the bus mastership hand-over that would not occur for a "
            "bus mastership hand-over after a non-locked bus cycle.\"")
DRIVEN_AGAIN = ("Once the processor takes the bus back, the source draws %s as two "
                "rails - driven, at either level. The drawing engine can show that only "
                "on a bus row, so here %s drawn driven high.")
BG_BOTH = ("BG is sampled negated at the first reference edge and asserted at the "
           "third (setup 41b, hold 42b); the source draws both rails between the two "
           "windows - it may do anything there - and the second rail is dashed here.")

# What each page has to say about its drawing, beyond the common text.
REMARKS = {
    '12-1': ["Cycle time and pulse widths (1, 4a, 4b) are measured at V<sub>M</sub>, "
             "1.5 V; rise and fall times (2, 3) between V<sub>L</sub> and "
             "V<sub>H</sub>. CLKEN is sampled asserted at the first reference edge, so "
             "BCLK rises there, and negated at the second, so BCLK does not; the source "
             "draws both rails of CLKEN between the two windows, and the second rail "
             "is dashed here. Unlike the other figures, this one marks 55 and 56 "
             "against CLK, which is what CLKEN is sampled by."],
    '12-2': ["The source points an arrow at the first reference edge with \"MODE "
             "SELECTS REGISTERED ON PREVIOUS BCLK EDGE\", bracketing it with the "
             "second: the mode selects on D15–D0 and IPL2–IPL0 are latched on the BCLK "
             "edge before the one at which RSTI is first sampled negated."],
    '12-3': ["The source shades D31–D0 OUT from its first transition, labelled "
             "\"PRECONDITIONED DATA OR WRITE DATA FROM PREVIOUS BUS CYCLE USING EXTRA "
             "DATA WRITE HOLD MODE\"; it is drawn here as valid. The figure labels the "
             "setup time of TA, TRA, TEA, TBI and TCI together as 22; the table splits "
             "it into 22a to 22e, one per signal.", ATTRIBUTES],
    '12-4': ["CLKEN is negated at the second reference edge, so BCLK does not rise "
             "there.", BG_BOTH, DRIVEN_AGAIN % ('LOCK and LOCKE', 'they are'),
             HANDOVER, re.sub("note:", "note 2:", ATTRIBUTES)],
    '12-5': [BG_BOTH, DRIVEN_AGAIN % ('SAS, LOCK and LOCKE', 'they are'), HANDOVER,
             re.sub("note:", "note 2:", ATTRIBUTES)],
    '12-6': ["CLA is sampled asserted at the third reference edge and negated at the "
             "fourth (setup 64, hold 65); the source draws both rails between the two "
             "windows, and the second rail is dashed here.",
             "The figure's note runs off the right edge of the page: \"NOTE: Address "
             "and attributes refer to the following signals: A31-A0, SIZ1, SIZ0, R/W, "
             "TT1, TT0, TM2-TM0, TLN1, TLN\" - Figure 12-3's note completes the list."],
    '12-7': ["The source draws BCLK and CLKEN only around the first reference edge; "
             "the second is the next CLK rising edge, from which it measures the "
             "address hold, 45a. They are drawn here as on the other figures. The "
             "table's numbering skips 44b, 44d, 45b and 45d."],
    '12-8': ["The lower four rows are timed from CLK, not BCLK - specifications 50, "
             "41d and 42d are \"CLK to\" or \"to CLK\" - and the source draws them "
             "under a CLK row of their own; the time axis is the same. The source's "
             "\"time passes\" breaks on RSTI, CDIS, MDIS, BB, BTT, IPEND and RSTO are "
             "left off."],
}

COMMON = ("The horizontal axis is time, and the vertical grid lines fall every half "
          "CLK period: CLK rises on every second one, and BCLK - \"not a pin signal "
          "name\" but the CLK edges at which CLKEN is asserted - rises with it where "
          "CLKEN is asserted. The source breaks CLK between those edges, since BCLK may "
          "run at the full, half or quarter CLK rate; it is drawn here as a plain "
          "clock. The source places everything schematically - nothing is to scale - "
          "so read the ordering and what each callout measures from the drawing, and "
          "the numbers from the tables below. The edges were taken from the source "
          "page's vector paths, not by eye.")


def rows(name):
    with open(os.path.join(HERE, name)) as f:
        return list(csv.DictReader(f))


def order(num):
    m = re.match(r'(\d+)([a-z]?)', num)
    return (int(m.group(1)), m.group(2)) if m else (999, num)


TABLE_NAMES = {'clock': 'Clock input specifications (§12.5)',
               'output': 'Output AC timing specifications (§12.6)',
               'input': 'Input AC timing specifications (§12.7)'}


def link(erratum):
    return '[%s](README.md#erratum-%s)' % (erratum, erratum.lower())


def cell(r):
    out = []
    for field in ('min', 'max'):
        v = r[field] or '—'
        if r[field] != r['printed_' + field]:
            v = '**%s**<sup>%s</sup>' % (v, link(r['errata']))
        out.append(v)
    return ' / '.join(out)


def grades(gs):
    gs = sorted(set(gs), key=float)
    return ' and '.join(['%s MHz' % g for g in gs]) if len(gs) < 3 else \
        ', '.join(gs[:-1]) + ' and %s MHz' % gs[-1]


def errata_notes(corrections, table, specs):
    """One line per erratum that touches a row of this table on the page."""
    by = collections.OrderedDict()
    for c in corrections:
        if c['table'] == table and c['num'] in specs:
            by.setdefault((c['erratum'], c['status'], c['field'], c['condition']),
                          []).append(c)
    out = []
    for (erratum, status, field, condition), cs in by.items():
        nums = sorted({c['num'] for c in cs}, key=order)
        values = collections.OrderedDict()
        for c in sorted(cs, key=lambda c: float(c['grade'])):
            values.setdefault(c['erratum_value'], []).append(c['grade'])
        what = 'the %simum of %s: %s' % (
            field, ' and '.join([', '.join(nums[:-1]), nums[-1]] if len(nums) > 1
                                else nums),
            ', '.join('%s ns at %s' % (v, grades(g)) for v, g in values.items()))
        printed = sorted({c['printed'] for c in cs})
        scope = cs[0]['scope']
        if condition:
            text = ('adds a condition, %s when %s. The manual has no such row; '
                    'it is added beside the unconditional one.' % (what, condition))
        elif status == 'applied':
            text = ('corrects %s; the manual prints %s. The corrected value is '
                    'shown.' % (what, ' or '.join(printed)))
        elif status == 'already printed':
            text = 'gives %s, which this edition of the manual already prints.' % what
        else:
            text = ('gives %s. Superseded: this edition prints %s, the lower and so '
                    'safer of the two for an output hold time, and that is kept.'
                    % (what, ' or '.join(printed)))
        out.append('- %s (%s) %s' % (link(erratum), scope, text))
    return out


def table_for(ac, notes, corrections, specs):
    mine = [r for r in ac if r['num'] in specs]
    out, used, tables = [], set(), []
    for table in ('clock', 'output', 'input'):
        part = [r for r in mine if r['table'] == table]
        if not part:
            continue
        tables.append(table)
        columns = []
        for r in part:
            if (r['grade'], r['pad']) not in columns:
                columns.append((r['grade'], r['pad']))
        by_spec = collections.OrderedDict()
        for r in sorted(part, key=lambda r: (order(r['num']), r['condition'] != '')):
            by_spec.setdefault((r['num'], r['condition']), []).append(r)
        head = ['Spec', 'Characteristic'] + [
            '%s MHz%s' % (g, ', pad %s' % p if p else '') for g, p in columns] + ['Unit']
        out += ['%s:' % TABLE_NAMES[table], '',
                '| ' + ' | '.join(head) + ' |',
                '|---|---|' + '--:|' * len(columns) + '---|']
        for (num, condition), rs in by_spec.items():
            marks = [m for m in rs[0]['footnotes'].split(',') if m]
            used |= {(table, m) for m in marks}
            cells = {(r['grade'], r['pad']): cell(r) for r in rs}
            label = num + ('<sup>%s</sup>' % ','.join(marks) if marks else '')
            what = rs[0]['characteristic'] + (', %s' % condition if condition else '')
            out.append('| %s | %s | %s | %s |'
                       % (label, what, ' | '.join(cells.get(c, '') for c in columns),
                          rs[0]['unit']))
        out.append('')
        feet = errata_notes(corrections, table, specs)
        if feet:
            out += ['Errata touching these rows:', ''] + feet + ['']
    feet = []
    for n in notes:
        if n['table'] not in tables:
            continue
        named = n['applies_to'].split(', ') if re.fullmatch(
            r'\d+[a-z]?(, \d+[a-z]?)*', n['applies_to']) else []
        if named and not set(named) & set(specs):
            continue                  # a note about rows this figure omits
        if n['applies_to'] == 'Frequency of Operation':
            continue                  # the figure has no frequency row
        where = ' *(%s table%s)*' % (n['table'], ': applies to %s' % n['applies_to']
                                     if n['applies_to'] else '')
        feet.append('- %s%s%s' % ('**%s** ' % n['marker'] if n['marker'] else '',
                                  n['text'], where))
    if feet:
        out += ['Notes printed under those tables:', ''] + feet
    return out


def main():
    ac = rows('ac-electrical-specifications.csv')
    notes = rows('ac-table-notes.csv')
    corrections = rows('errata-corrections.csv')
    for slug, title, page, folio, specs in FIGURES:
        number = slug.split('-')[1] + '-' + str(int(slug.split('-')[2]))
        known = {r['num'] for r in ac}
        assert set(specs) <= known, set(specs) - known
        out = ['# Figure %s. %s' % (number, title), '',
               'M68060 User\'s Manual, PDF page %d (printed %s). Section 12 applies to '
               'the MC68060, MC68LC060 and MC68EC060 alike.' % (page, folio), '',
               '![Figure %s](%s.svg)' % (number, slug), '', COMMON, '']
        out += [r + '\n' for r in REMARKS[number]]
        out += ['## Specifications marked on this figure', '',
                'Each cell is *minimum / maximum*; an em dash is the manual\'s own "not '
                'specified".%s A value in bold is corrected by the erratum it links to; every limit comes from '
                '[`ac-electrical-specifications.csv`](ac-electrical-specifications.csv). '
                'The errata sheet (October 1996) predates the 75 MHz grade, whose '
                'columns are as printed.' % (
                    ' The output table has two columns per grade, "Pad Starts at '
                    '5.5 V" and "Pad Starts at V<sub>CC</sub>" (see its note 2).'
                    if any(r['table'] == 'output' and r['num'] in specs for r in ac)
                    else ''), '']
        out += table_for(ac, notes, corrections, specs) + ['']
        out += ['The figure is generated by `make-figure-svg.py`; this page by '
                '`make-figure-pages.py`.']
        with open(os.path.join(HERE, slug + '.md'), 'w') as f:
            f.write('\n'.join(out).rstrip() + '\n')
        print('%-52s %d specifications' % (slug + '.md:', len(specs)))


if __name__ == '__main__':
    main()
