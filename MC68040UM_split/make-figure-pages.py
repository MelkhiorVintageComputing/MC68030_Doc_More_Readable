#!/usr/bin/env python3
"""Write one markdown page per M68040 AC timing figure.

The manual draws each timing figure four times - once in Section 11 for the
MC68040 and once in each of Appendices A, B and C for the MC68LC040, the
MC68EC040 and the MC68040V/MC68EC040V - with the same signals and the same
callouts, and prints each part's limits in its own tables. One page per
figure brings the drawing and all four parts' limits together.

Which rows a figure marks is listed by hand below, because the figures
number some callouts by stem: "41" is BG's setup time (41b) on Figure 11-4,
BB's (41a) on 11-5, and CDIS/MDIS's and IPLx's (41c, 41d) on 11-7. Every
callout printed on each figure is accounted for.
"""
import collections
import csv
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))

DEVICES = [('MC68040', '11'), ('MC68LC040', 'A'), ('MC68EC040', 'B'),
           ('MC68040V/MC68EC040V', 'C')]

# (slug, title, svg, {device: (figure number, PDF page)}, specifications)
FIGURES = [
    ('figure-11-01-clock-input-timing', 'Clock Input Timing Diagram',
     'figure-11-01-clock-input-timing.svg',
     {'MC68040': ('11-1', 331), 'MC68LC040': ('A-4', 369),
      'MC68EC040': ('B-7', 389), 'MC68040V/MC68EC040V': ('C-12', 417)},
     ['1', '2', '3', '4a', '4b', '5', '6,7', '8a', '8b', '10']),
    ('figure-11-02-drive-levels', 'Drive Levels and Test Points for AC '
     'Specifications', None,
     {'MC68040': ('11-2', 334), 'MC68040V/MC68EC040V': ('C-11', 414)}, []),
    ('figure-11-03-read-write-timing', 'Read/Write Timing',
     'figure-11-03-read-write-timing.svg',
     {'MC68040': ('11-3', 335), 'MC68LC040': ('A-5', 372),
      'MC68EC040': ('B-8', 392), 'MC68040V/MC68EC040V': ('C-13', 420)},
     ['11', '12', '13', '14', '15', '16', '18', '19', '20', '21', '22a', '22b',
      '22c', '22d', '23', '24', '25']),
    ('figure-11-04-bus-arbitration-timing', 'Bus Arbitration Timing',
     'figure-11-04-bus-arbitration-timing.svg',
     {'MC68040': ('11-4', 336), 'MC68LC040': ('A-6', 373),
      'MC68EC040': ('B-9', 393), 'MC68040V/MC68EC040V': ('C-14', 421)},
     ['11', '12', '13', '14', '20', '21', '38', '39', '40', '41b', '42', '43']),
    ('figure-11-05-snoop-hit-timing', 'Snoop Hit Timing',
     'figure-11-05-snoop-hit-timing.svg',
     {'MC68040': ('11-5', 337), 'MC68LC040': ('A-7', 374),
      'MC68EC040': ('B-10', 394), 'MC68040V/MC68EC040V': ('C-15', 422)},
     ['12', '15', '16', '18', '19', '20', '21', '39', '41a', '42', '43', '44a',
      '44b', '44c', '44d', '44e', '45', '46', '47', '48', '49']),
    ('figure-11-06-snoop-miss-timing', 'Snoop Miss Timing',
     'figure-11-06-snoop-miss-timing.svg',
     {'MC68040': ('11-6', 338), 'MC68LC040': ('A-8', 375),
      'MC68EC040': ('B-11', 395), 'MC68040V/MC68EC040V': ('C-16', 423)},
     ['12', '22a', '22b', '22d', '23', '41a', '42', '43', '44a', '44b', '44c',
      '44d', '44e', '45', '46', '47']),
    ('figure-11-07-other-signal-timing', 'Other Signal Timing',
     'figure-11-07-other-signal-timing.svg',
     {'MC68040': ('11-7', 339), 'MC68LC040': ('A-9', 376),
      'MC68EC040': ('B-12', 395), 'MC68040V/MC68EC040V': ('C-17', 424)},
     ['12', '41c', '41d', '42', '50', '51', '52', '53', '54']),
]

# What each page has to say about its drawing, beyond the common text.
REMARKS = {
    '11-1': "Drawn by hand: it has two clocks, at different rates, and its "
            "callouts are measured against voltage thresholds rather than "
            "clock edges. The dashed BCLK edges bound the PCLK-to-BCLK skew, "
            "specification 10, in either direction. The MC68040V and "
            "MC68EC040V have no PCLK: Figure C-12 draws BCLK alone, and their "
            "table has no specifications 1 to 4 or 10.",
    '11-3': "The figure labels the setup time of TA, TEA, TCI and TBI "
            "together as 22; the tables split it into 22a to 22d, one per "
            "signal.",
    '11-4': "Once the processor takes the bus back, the source draws LOCK "
            "and LOCKE as two rails - driven, at either level. The drawing "
            "engine can show that only on a bus row, so here they are drawn "
            "driven high.",
    '11-6': "The figure labels the setup time of TA, TEA and TBI together "
            "as 22; the tables split it into 22a, 22b and 22d. The source "
            "writes \"SNOOP\" inside the SC1, SC0 waveform.",
    '11-7': "The source breaks RSTO and RSTI with a \"time passes\" mark. "
            "The drawing engine's break runs the full height of a figure, "
            "which would claim every signal breaks, so it is left off. "
            "Specifications 53 and 54 - mode select setup and hold around "
            "RSTI - exist only for the MC68040; the appendices' versions of "
            "this figure do not mark them and their tables do not have them.",
}

COMMON = ("The horizontal axis is time, measured from BCLK: BCLK rises at "
          "each grid line it crosses going up. The source places everything "
          "schematically - nothing is to scale - so read the ordering and "
          "what each callout measures from the drawing, and the numbers from "
          "the tables below.")

DRIVE_LEVELS = """This figure defines how every other AC specification in the section is
measured - the voltage each input is driven to, and the threshold each output delay and
each setup or hold time is taken at. It carries no specification of its own, so there is
nothing to tabulate beside it, and it is reproduced here as its legend and notes rather
than redrawn.

The legend and notes printed under Figure 11-2, verbatim:

**NOTES:**

1. This output timing is applicable to all parameters specified relative to the rising
   edge of the clock.
2. This input timing is applicable to all parameters specified relative to the rising
   edge of the clock.
3. This timing is applicable to all parameters specified relative to the negation of the
   RSTI signal.

**LEGEND:**

- **A.** Maximum output delay specification.
- **B.** Minimum output hold time.
- **C.** Minimum input setup time specification.
- **D.** Minimum input hold time specification.
- **E.** Mode select setup time to RSTI negated.
- **F.** Mode select hold time from RSTI negated.

Appendix C repeats the figure for the MC68040V and MC68EC040V as Figure C-11 (PDF page
414). Appendices A and B do not: the MC68LC040 and MC68EC040 sections refer back to the
MC68040's conventions.
"""


def rows(name):
    with open(os.path.join(HERE, name)) as f:
        return list(csv.DictReader(f))


def order(num):
    m = re.match(r'(\d+)([a-z]?)', num)
    return (int(m.group(1)), m.group(2)) if m else (999, num)


TABLE_NAMES = {'clock': 'Clock AC timing', 'output': 'Output AC timing',
               'input': 'Input AC timing'}


def table_for(device, ac, notes, specs):
    """One device's limits for the given specifications, and its notes.

    One sub-table per source table: the MC68040's output timing has a
    large-buffer and a small-buffer column per grade and its input timing
    does not, so the two cannot share columns.
    """
    mine = [r for r in ac if r['device'] == device and r['num'] in specs]
    if not mine:
        return []
    out, used, tables = [], set(), []
    for table in ('clock', 'output', 'input'):
        part = [r for r in mine if r['table'] == table]
        if not part:
            continue
        tables.append(table)
        columns = []
        for r in part:
            if (r['grade'], r['buffer']) not in columns:
                columns.append((r['grade'], r['buffer']))
        by_spec = collections.OrderedDict()
        for r in sorted(part, key=lambda r: order(r['num'].split(',')[0])):
            by_spec.setdefault(r['num'], []).append(r)
        head = ['Spec', 'Characteristic'] + [
            '%s MHz%s' % (g, ' %s' % b if b else '') for g, b in columns] + ['Unit']
        out += ['%s:' % TABLE_NAMES[table], '',
                '| ' + ' | '.join(head) + ' |',
                '|---|---|' + '--:|' * len(columns) + '---|']
        for num, rs in by_spec.items():
            marks = [m for m in rs[0]['footnotes'].split(',') if m]
            used |= {(table, m) for m in marks}
            cells = {(r['grade'], r['buffer']): '%s / %s' % (r['min'] or '—',
                                                             r['max'] or '—')
                     for r in rs}
            label = num + ('<sup>%s</sup>' % ','.join(marks).replace('*', '&ast;')
                           if marks else '')
            out.append('| %s | %s | %s | %s |'
                       % (label, rs[0]['characteristic'],
                          ' | '.join(cells.get(c, '') for c in columns),
                          rs[0]['unit']))
        out.append('')
    feet = []
    for n in notes:
        if n['device'] != device or n['table'] not in tables:
            continue
        named = re.findall(r'\b(\d+[a-z]?)\b', n['applies_to'])
        if named and not set(named) & set(specs):
            continue                  # a note about rows this figure omits
        if (n['table'], n['marker']) in used or n['applies_to']:
            where = ' *(%s table: applies to the %s)*' % (
                n['table'], n['applies_to']) if n['applies_to'] else \
                ' *(%s table)*' % n['table']
            feet.append('- **%s** %s%s' % (n['marker'].replace('*', '&ast;'),
                                         n['text'], where))
    if feet:
        out += ['Notes printed under those tables:', ''] + feet
    return out


# Appendix C's four LPSTOP figures. They are not redrawn: they break
# individual rows with "time passes" marks, write bus values inside the
# waveforms and annotate spans in clocks, none of which the drawing engine can
# show without misrepresenting the figure. Their specifications are tabulated.
LPSTOP = [
    ('C-18', 425, 'Going into LPSTOP with Arbitration',
     ['11', '12', '18', '19', '22a', '23', '38', '39', '42']),
    ('C-19', 426, 'LPSTOP no Arbitration, CPU is Master',
     ['11', '12', '18', '19', '22a', '23']),
    ('C-20', 427, 'Exiting LPSTOP with Interrupt', ['A', 'B', 'D', 'Z']),
    ('C-21', 427, 'Exiting of LPSTOP with RESET', ['W', 'B', 'V', 'Z']),
]

LPSTOP_INTRO = """# Figures C-18 to C-21. LPSTOP Timing — MC68040V and MC68EC040V

The 3.3 V parts add a low-power stop mode, and Appendix C draws four timing figures for
entering and leaving it (PDF pages 425–427). They are **not redrawn**: they break single
rows with "time passes" marks, write bus values inside the waveforms (`$FFFFFFFE`,
`DATA`) and annotate spans in clocks ("124 CLOCKS"), none of which the drawing engine
used for the other figures can show without misrepresenting them. Open the source pages
alongside this one.

Two of the four use the ordinary bus specifications; the other two use six that exist only
for these parts and are numbered with letters - W and A in the output table, B, D, V and Z
in the input table. Each cell is *minimum / maximum*, as printed, from
[`ac-electrical-specifications.csv`](ac-electrical-specifications.csv). These two tables
are headed PRELIMINARY in the source.
"""


def lpstop_page(ac, notes):
    device = 'MC68040V/MC68EC040V'
    out = [LPSTOP_INTRO]
    for number, page, title, specs in LPSTOP:
        out += ['## Figure %s. %s' % (number, title), '',
                'PDF page %d.' % page, '']
        out += table_for(device, ac, notes, specs) + ['']
    with open(os.path.join(HERE, 'figure-c-18-to-c-21-lpstop-timing.md'), 'w') as f:
        f.write('\n'.join(out).rstrip() + '\n')
    print('%-44s %d figures' % ('figure-c-18-to-c-21-lpstop-timing.md:', len(LPSTOP)))


def main():
    ac = rows('ac-electrical-specifications.csv')
    notes = rows('ac-table-notes.csv')
    for slug, title, svg, where, specs in FIGURES:
        number = where['MC68040'][0]
        out = ['# Figure %s. %s' % (number, title), '']
        copies = ', '.join('Figure %s (PDF page %d, %s)' % (f, p, d)
                           for d, (f, p) in where.items())
        out += ['M68040 User\'s Manual. The source draws this figure as %s.'
                % copies, '']
        if svg is None:
            out.append(DRIVE_LEVELS)
        else:
            out += ['![Figure %s](%s)' % (number, svg), '', COMMON, '']
            if number in REMARKS:
                out += [REMARKS[number], '']
            out += ['## Specifications marked on this figure', '',
                    'Each cell is *minimum / maximum*, as printed; an em dash is the '
                    'manual\'s own "not specified". A part missing from a section '
                    'below has no such table. Every limit comes from '
                    '[`ac-electrical-specifications.csv`](ac-electrical-specifications.csv).',
                    '']
            for device, _ in DEVICES:
                if device not in where:
                    continue
                body = table_for(device, ac, notes, specs)
                if not body:
                    continue
                out += ['### %s' % device, ''] + body + ['']
            made = ('drawn by hand' if number == '11-1'
                    else 'generated by `make-figure-svg.py`')
            out += ['The figure is %s; this page by `make-figure-pages.py`.' % made]
        with open(os.path.join(HERE, slug + '.md'), 'w') as f:
            f.write('\n'.join(out).rstrip() + '\n')
        print('%-44s %s' % (slug + '.md:', '%d specifications' % len(specs)
                            if specs else 'legend only'))
    lpstop_page(ac, notes)


if __name__ == '__main__':
    main()
