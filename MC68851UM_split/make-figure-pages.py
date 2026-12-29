#!/usr/bin/env python3
"""Write one markdown page per MC68851 timing figure, Figures 12-2 to 12-11.

Each page puts the redrawn figure beside the limits of every specification
it marks, from ac-electrical-specifications.csv, at all three speed grades,
with the notes those rows carry. The manual prints the AC tables on pages
12-3 to 12-8 and the figures on foldouts at the back of the book, so reading
a callout means turning between the two; this puts them together.

Which specifications a figure marks is not typed in again here: the callout
numbers are read back out of the figure's SVG, which make-figure-svg.py
draws from the source page. Each page then compares them with the AC table's
own "Figure Ref." column, and says where the two disagree.

    python3 make-figure-svg.py && python3 make-figure-pages.py
"""
import csv
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))

GRADES = [('12.5 MHz', 'f12'), ('16.67 MHz', 'f16'), ('20 MHz', 'f20')]

# (figure, slug, title as listed, PDF page, where it is printed)
FIGURES = [
    ('2', 'figure-12-02-clock-input-timing', 'Clock Input Timing Diagram', 247, 'page 12-3'),
    ('3', 'figure-12-03-mc68851-initiated-read-cycle', 'MC68851 Initiated Read Cycle', 337,
     'Foldout-1'),
    ('4', 'figure-12-04-mc68851-initiated-write-cycle', 'MC68851 Initiated Write Cycle', 339,
     'Foldout-2'),
    ('5', 'figure-12-05-synchronous-mode-translation', 'Synchronous Mode Translation', 341,
     'Foldout-3'),
    ('6', 'figure-12-06-logical-master-relinquish-and-retry',
     'Logical Master Relinquish and Retry Timing Diagram', 343, 'Foldout-4'),
    ('7', 'figure-12-07-logical-bus-arbitration-by-asynchronous-master',
     'Logical Bus Arbitration by Asynchronous Master Timing Diagram', 345, 'Foldout-5'),
    ('8', 'figure-12-08-physical-bus-arbitration', 'Physical Bus Arbitration Timing Diagram',
     347, 'Foldout-6'),
    ('9', 'figure-12-09-cpu-space-read',
     'CPU Space Read From MC68851 or From Other Coprocessor (CLI Asserted by MC68851) '
     'Timing Diagram', 349, 'Foldout-7'),
    ('10', 'figure-12-10-cpu-space-write',
     'CPU Space Write to MC68851 or To Other Coprocessor (CLI Asserted by MC68851) '
     'Timing Diagram', 351, 'Foldout-8'),
    ('11', 'figure-12-11-reset-and-mode-select', 'Reset and Mode Select Timing Diagram', 353,
     'Foldout-9'),
]

BUS = ("The horizontal axis is bus states: each grid line is a clock edge, rising at the "
       "start of the even states the source labels S0, S2 and S4. The line weights are the "
       "source's own key - heavy where the MC68851 drives a signal, medium for the main "
       "processor, light for an external device or alternate bus master - and a signal "
       "released to high impedance is drawn on the middle rail, light. Names are drawn "
       "without the overbars of the source; Table 3-2 gives which signals are active low. "
       "The source is schematic, nothing is to scale, so read the ordering and what each "
       "callout measures from the drawing, and the numbers from the table below. The edges "
       "were measured off a 300 dpi rendering of the scan against the clock row.")

CLOCK = ("A single clock waveform with no bus states to lay out against, so it is drawn "
         "directly rather than with the timing-diagram engine. The thresholds and what "
         "each callout measures are the source's.")

SWAPPED = ("The tables cite 40B for Figure 12-4 only and 41B for Figures 12-4 and 12-9, "
           "but Figure 12-9 draws 40B and not 41B. The figure is the likelier to be "
           "right: 40B, \"Clock Low to DBDIS Negated\", is given for a write by the "
           "MC68851 *or a read from it (O)* - which is this figure - while 41B is the "
           "clock-high-to-DBDIS-asserted time of a write the MC68851 initiates.")

REMARKS = {
    '3': ["Both acknowledge rows are labelled DSACKx in the source: they are the first "
          "and the second of DSACK0 and DSACK1 to be asserted, and 31A, \"DSACKx Asserted "
          "to DSACKx Valid (Assertion Skew)\", is the time between them.",
          "HALT is drawn at both levels after 60, the hold time for a retry: it may be "
          "negated or stay asserted from there.",
          "12 and 12A share one dimension - PAS and DS negate together in a read - and "
          "are drawn as the source draws them, two discs on one arrow."],
    '4': ["The address row is labelled \"PA0-PA31, LA0-LA8, SIZ0/SIZ1, FC0-FC3\" - "
          "Figure 12-3, drawing the same bus, has \"PA8-PA31, A0-A7\", which is what the "
          "MC68851 has: there are no PA0-PA7 or LA0-LA7 pins. The label is kept as "
          "printed.",
          "64, DBDIS negated to data bus impedance change, is drawn twice, as in the "
          "source. BERR, HALT and the asynchronous inputs are asserted and not shown "
          "negated again."],
    '5': ["120A, \"PAS Negated to Physical Address Invalid\" for a synchronous master, is "
          "drawn on this figure, which shows a synchronous translation; the tables cite "
          "it for Figure 12-7 only, which draws 120B instead.",
          "BERR, HALT and LBRO are drawn light while released and heavy once the "
          "MC68851 asserts them, as in the source. 115 and 116 share a dimension."],
    '6': ["The source breaks every row between the thirteenth and fourteenth states "
          "(\"time passes\"); the break is drawn across the figure here.",
          "84 is drawn here as on Figure 12-5, though the tables cite it for 12-5 only. "
          "Its own wording names this figure - \"Clock Transition to HALT/BERR/LBRO "
          "Asserted (Logical Master Relinquish and Retry)\" - so the citation is the "
          "likelier to be incomplete.",
          "LBGI is an input, granted by the main processor, but the source draws it at "
          "the MC68851's heavy weight - Figure 12-7 draws it at the processor's. It is "
          "drawn as printed. BERR, HALT and LBGACK are drawn light while released and "
          "heavy while the MC68851 asserts them."],
    '7': ["**47C** is printed on this figure - the setup of LAS to the clock edge that "
          "samples it - but neither AC table has a row 47C, and Table 12-1 does not "
          "list it.",
          "The tables cite 120A for this figure; it draws 120B, the asynchronous one, "
          "and 120A is on Figure 12-5.",
          "LBGI and LBGO are drawn at both levels after their last edges, as in the "
          "source: either may be asserted for the next arbitration."],
    '8': ["The source's Note 1, on the LAS row: \"This depiction of LAS is inconsistent "
          "with the MC68851 bus cycle depicted but is included to show signal "
          "relationships when the MC68851 is performing a translation.\"",
          "The source's ruler labels every state of the first bus cycle, S0 to S5, "
          "unlike the other figures. §12.6's introduction says a CPU space access is "
          "\"shown in Figure 12-8\"; it is this figure, physical bus arbitration - CPU "
          "space accesses are Figures 12-9 and 12-10."],
    '9': [SWAPPED,
          "The data the MC68851 returns is drawn heavy between the lighter bus traffic "
          "before and after it, as in the source; Sw marks the wait states. The "
          "acknowledges are light while released and heavy while the MC68851 drives "
          "them."],
    '10': ["The source breaks every row between the second and third wait states (\"time "
           "passes\"); the break is drawn across the figure here. Unlike Figure 12-9, this "
           "one puts the discs of 93A, 93B and 97 after the dimension rather than before "
           "it."],
    '11': ["This figure is drawn in another style from the rest, and has no key: a "
           "square-wave clock, and rows in an unknown state hatched - crossed for DBDIS, "
           "BUS CONTROL and LAS, slanted for the data bus. Its unit of time is one clock "
           "cycle, not one bus state, and its line weights are copied as printed but say "
           "nothing about who drives what (LAS, an input, is drawn heavy). The break "
           "stands for the rest of the reset period: 79, the reset width once V<sub>CC</sub> is "
           "active and stable, is 512 clocks.",
           "The source prints this figure turned a quarter-turn on its page."],
}

SPEC = ("Each cell is *minimum / maximum*, as printed in §12.5 (clock input, printed "
        "page 12-3) and §12.6 (all bus operations, 12-4 to 12-8); an em dash is the "
        "manual's own \"not specified\". A letter in superscript is a note of the "
        "table, given in full below it; **Mode** is the table's own column (note b: T "
        "table walk, M mapping for a logical master - MS synchronous, MA asynchronous, "
        "MX either - O access to the MC68851's registers, X any). Every limit comes from "
        "[`ac-electrical-specifications.csv`](ac-electrical-specifications.csv).")


def rows(name):
    with open(os.path.join(HERE, name)) as f:
        return list(csv.DictReader(f))


def order(num):
    m = re.match(r'(\d+)([A-Z]?)', num)
    return (int(m.group(1)), m.group(2)) if m else (0, '')


def nums_of(r):
    return [n.strip() for n in r['num'].split(',') if n.strip()]


def callouts(slug):
    svg = open(os.path.join(HERE, slug + '.svg')).read()
    return sorted(set(re.findall(r'<text class="num"[^>]*>([^<]+)</text>', svg)), key=order)


def sup(letters):
    return '<sup>%s</sup>' % ','.join(letters) if letters else ''


def table(spec_rows, figure, drawn):
    marks = {}
    for r in spec_rows:
        for k, v in (kv.split('=') for kv in r['value_notes'].split()):
            marks[(r['num'], k)] = v
    head = ['Spec', 'Characteristic', 'Mode'] + [g for g, _ in GRADES] + ['Unit']
    out = ['| ' + ' | '.join(head) + ' |', '|---|---|---|' + '--:|' * len(GRADES) + '---|']
    used, notes = set(), []
    chosen = [r for r in spec_rows
              if set(nums_of(r)) & set(drawn) or (figure == '2' and r['table'] == 'clock')]
    for r in sorted(chosen, key=lambda r: order(nums_of(r)[0]) if nums_of(r) else (0, '')):
        cells = []
        for _, g in GRADES:
            pair = []
            for side in ('min', 'max'):
                v = r['%s_%s' % (g, side)] or '—'
                m = marks.get((r['num'], '%s_%s' % (g, side)))
                if m:
                    used.add(m)
                pair.append(v + sup([m] if m else []))
            cells.append(' / '.join(pair))
        for col in ('num_note', 'mode_note'):
            used |= set(r[col].split())
        mode = (r['mode'] or '—') + sup(r['mode_note'].split())
        num = (r['num'] or '—') + sup(r['num_note'].split())
        out.append('| %s | %s | %s | %s | %s |' % (num, r['characteristic'], mode,
                                                  ' | '.join(cells), r['unit']))
        if r['note']:
            notes.append('- **%s**: %s' % (r['num'] or r['characteristic'], r['note']))
    return out, used, notes, chosen


def main():
    spec_rows = rows('ac-electrical-specifications.csv')
    note_text = {n['marker']: n['text'] for n in rows('ac-table-notes.csv')}
    known = {n for r in spec_rows for n in nums_of(r)}
    for figure, slug, title, pdf, where in FIGURES:
        drawn = callouts(slug)
        cited = sorted({n for r in spec_rows if figure in [f.strip() for f in
                                                           r['figures'].split(',')]
                        for n in nums_of(r)}, key=order)
        out = ['# Figure 12-%s. %s' % (figure, title), '',
               "MC68851 Paged Memory Management Unit User's Manual, %s (PDF page %d of "
               "`../MC68851_PMMU_Users_Manual_3ed_1988.pdf`; in this directory, part `%s`)."
               % (where, pdf, '15-section-12-electrical-specifications.pdf' if figure == '2'
                  else '21-timing-diagram-foldouts.pdf'), '',
               '![Figure 12-%s](%s.svg)' % (figure, slug), '',
               CLOCK if figure == '2' else BUS, '']
        for remark in REMARKS.get(figure, []):
            out += [remark, '']
        out += ['## Specifications marked on this figure', '', SPEC, '']
        body, used, notes, chosen = table(spec_rows, figure, drawn)
        out += body
        missing = [n for n in drawn if n not in known]
        extra = [n for n in drawn if n in known and n not in cited]
        absent = [n for n in cited if n not in drawn]
        if missing:
            out += ['', 'Printed on the figure but in neither AC table: %s.'
                    % ', '.join('**%s**' % n for n in missing)]
        if extra or absent:
            out += ['', 'Against the tables\' "Figure Ref." column: %s.' % '; '.join(
                [x for x in (
                    'drawn here but not cited for this figure - %s' % ', '.join(extra) if extra
                    else '',
                    'cited for this figure but not drawn on it - %s' % ', '.join(absent)
                    if absent else '') if x])]
        elif not missing:
            out += ['', 'Every callout on the figure is cited for it in the tables\' '
                    '"Figure Ref." column, and every specification cited for it is drawn.']
        if notes:
            out += ['', 'On these rows:', ''] + notes
        if used:
            out += ['', '### Notes', '']
            out += ['- **%s** %s' % (m, note_text[m]) for m in sorted(used)]
        out += ['', 'The figure is drawn by [`make-figure-svg.py`](make-figure-svg.py) and this '
                'page by [`make-figure-pages.py`](make-figure-pages.py).']
        with open(os.path.join(HERE, slug + '.md'), 'w') as f:
            f.write('\n'.join(out).rstrip() + '\n')
        print('%-62s %2d callouts, %2d rows%s' % (
            slug + '.md:', len(drawn), len(chosen),
            ''.join([', not in the tables: ' + ' '.join(missing) if missing else '',
                     ', not cited: ' + ' '.join(extra) if extra else '',
                     ', not drawn: ' + ' '.join(absent) if absent else ''])))


if __name__ == '__main__':
    main()
