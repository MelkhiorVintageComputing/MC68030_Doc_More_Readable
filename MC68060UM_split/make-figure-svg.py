#!/usr/bin/env python3
"""Generate the redrawn M68060 timing figures as SVG.

Figures 12-1 to 12-8 of MC68060UM.pdf, Section 12 (PDF pages 345 and 348 to
354). Section 12 is a later replacement for the manual's original (its list
of illustrations still names the old figures), and these are its figures.

Where the numbers come from
---------------------------
Unlike the earlier manuals' figures, these were not measured by eye. Every
edge, every crossing and every callout tick below was read from the page's
vector paths (`mutool draw -F trace`): the dashed reference lines fall on an
exact grid - 72 points apart on every page but Figure 12-7's, where they are
66.5 apart - and each signal's slanted edges, horizontal rails and the
callouts' arrow tips were converted to that grid and rounded to a hundredth.
The unit of time is half the spacing of the dashed lines, so the reference
edges are at 0, 2, 4 ...

What the reference lines are
----------------------------
The source draws three clock rows: CLK, the input clock; BCLK, which "is not
a pin signal name. It is a virtual bus clock where the BCLK rising edge
coincides with that of CLK when CLKEN is asserted" (the notes to the AC
tables); and CLKEN. The dashed lines are CLK rising edges. The source breaks
CLK between them with "time passes" marks, since BCLK may run at the full,
half or quarter CLK rate; it is drawn here as a plain clock rising on every
reference line, which is all the figures use it for. BCLK and CLKEN are
drawn as the source draws them, so where CLKEN is negated at a reference line
(Figures 12-1 and 12-4) BCLK does not rise there.

Rows drawn at both levels
-------------------------
Four rows are drawn with both rails between two sampling windows - the
signal is sampled at one level at the first reference edge and at the other
level at a later one, and may do anything in between: CLKEN in Figure 12-1,
BG in Figures 12-4 and 12-5, and CLA in Figure 12-6. The second rail is drawn
dashed here.

Simplifications, each noted on its figure page: the source's "time passes"
breaks on individual rows are left off (the drawing engine's break would cut
every row); where LOCK, LOCKE and SAS are driven again at either level once
the processor takes the bus back, they are drawn driven high; Figure 12-7
draws BCLK and CLKEN only around its first reference edge and they are drawn
regular here.

    python3 make-figure-svg.py          # write every figure
    python3 make-figure-svg.py 3 5      # only figures 12-3 and 12-5
"""
import os
import sys

from timingsvg import Fig

HERE = os.path.dirname(os.path.abspath(__file__))

NOLABELS = lambda n: [''] * n
ATTR = "ADDRESS &|ATTRIBUTES"


def clocks(f, bclk=((0, 1), (1, 0), (2, 1), (3, 0), (4, 1), (5, 0), (6, 1), (7, 0)),
           clken=((-0.44, 0), (0.44, 1), (1.56, 0), (2.44, 1), (3.56, 0), (4.44, 1),
                  (5.56, 0), (6.44, 1)), order=('CLK', 'BCLK', 'CLKEN'), lanes=None):
    """The three clock rows. BCLK and CLKEN default to every reference
    edge, as Figures 12-3, 12-5 and 12-6 draw them."""
    lanes = lanes or {}
    end = f.states + f.trail - 0.2
    bclk = [e for e in bclk if e[0] < end]
    clken = [e for e in clken if e[0] < end]
    for name in order:
        if name == 'CLK':
            f.clock('CLK', label='CLK', lanes=lanes.get('CLK', 0))
        elif name == 'BCLK':
            f.level('BCLK', list(bclk), start=0, label='BCLK', lanes=lanes.get('BCLK', 0))
        else:
            f.level('CLKEN', list(clken), start=1, label='CLKEN',
                    lanes=lanes.get('CLKEN', 1))


# ---------------------------------------------- 12-1. clock input timing ----
def fig1():
    f = Fig("Figure 12-1. Clock Input Timing Diagram - M68060", states=6,
            labels=NOLABELS(6), lead=1.2, trail=1.0)
    f.clock('CLK', label='CLK', lanes=2)
    f.level('BCLK', [(0, 1)], start=0, label='BCLK', lanes=1)
    f.level('CLKEN', [(-0.44, 0), (0.44, 1), (2.44, 0)], start=1, label='CLKEN',
            lanes=1)
    f.alt('CLKEN', 0.44, 1.56, level=0)
    # cycle time and pulse widths at VM; rise and fall time between VL and VH
    f.span('CLK', 0, 0, 2, '1', 'in')
    f.span('CLK', 0, 3.95, 4.05, '2', 'outL')
    f.span('CLK', 0, 4.95, 5.05, '3', 'outR')
    f.span('CLK', 1, 0, 1, '4a', 'in')
    f.span('CLK', 1, 1, 2, '4b', 'in')
    f.span('BCLK', 0, -0.39, 0, '55', 'outL')
    f.span('BCLK', 0, 1.61, 2, '55', 'outR')
    f.span('CLKEN', 0, 0, 0.39, '56', 'outL')
    f.span('CLKEN', 0, 2, 2.39, '56', 'outR')
    return f


# ------------------------------------------ 12-2. reset configuration timing ----
def fig2():
    f = Fig("Figure 12-2. Reset Configuration Timing - M68060", states=3,
            labels=NOLABELS(3), lead=1.4, trail=1.2)
    clocks(f, bclk=[(0, 1), (1, 0), (2, 1)],
           clken=[(-0.44, 0), (0.44, 1), (1.56, 0), (2.44, 1)],
           lanes={'CLKEN': 1})
    f.level('RSTI', [(1.41, 1)], start=0, label='RSTI', lanes=1)
    f.bus('MODE', [(0, 'z'), (-0.42, 'v'), (0.46, 'z')],
          label='D15-D0 IN|IPL2-IPL0', lanes=1)
    f.span('CLKEN', 0, 1.43, 2, '51', 'outR')
    f.span('RSTI', 0, -0.38, 0, '53', 'outR')
    f.span('MODE', 0, 0, 0.43, '54', 'outR')
    return f


# ---------------------------------------------- 12-3. read/write timing ----
def fig3():
    f = Fig("Figure 12-3. Read/Write Timing - M68060", states=5,
            labels=NOLABELS(5), trail=1.2)
    clocks(f)
    f.bus('ATTR', [(0, 'v'), (0.5, 'v'), (4.5, 'v')], label=ATTR, lanes=2)
    f.level('TS', [(0.43, 0), (2.43, 1), (4.56, 0)], label='TS', lanes=2)
    f.level('TIP', [(0.43, 0), (4.43, 1)], label='TIP', lanes=2)
    f.bus('DIN', [(0, 'v'), (0.5, 'z'), (3.56, 'v'), (4.43, 'z')],
          label='D31-D0 IN|(READ)', lanes=2)
    f.bus('DOUT', [(0, 'z'), (0.56, 'v'), (2.5, 'v'), (4.43, 'z')],
          label='D31-D0 OUT|(WRITE)', lanes=2)
    f.level('SAS', [(2.43, 0), (4.43, 1)], label='SAS', lanes=2)
    f.level('TA', [(3.56, 0), (4.43, 1)], label='TA, TRA, TEA,|TBI, TCI', lanes=2)
    f.level('AVEC', [(3.56, 0), (4.43, 1)], label='AVEC', lanes=1)

    f.span('CLKEN', 0, 0, 0.59, '11', 'outL')
    f.span('ATTR', 0, 4, 4.40, '12', 'outR')
    f.span('ATTR', 1, 0, 0.48, '13', 'outL')
    f.span('TS', 0, 2, 2.38, '60', 'outR')
    f.span('TS', 1, 0, 0.48, '14', 'outL')
    f.span('TIP', 0, 4, 4.38, '12', 'outR')
    f.span('TIP', 1, 0, 0.49, '17', 'outR')
    f.span('TIP', 1, 3.59, 4, '15', 'outL')
    f.span('DIN', 0, 4, 4.40, '16', 'outR')
    f.span('DIN', 1, 2, 2.59, '18', 'outL')
    f.span('DIN', 1, 4, 4.49, '21', 'outR')
    f.span('DOUT', 0, 4, 4.40, '19', 'outR')
    f.span('DOUT', 1, 2, 2.48, '57', 'outL')
    f.span('SAS', 0, 4, 4.38, '58', 'outR')
    f.span('SAS', 1, 3.60, 4, '22', 'outR')
    f.span('TA', 0, 4, 4.38, '23', 'outL')
    f.span('TA', 1, 3.60, 4, '24', 'outR')
    f.span('AVEC', 0, 4, 4.38, '25', 'outL')
    return f


# ---------------------------------------- 12-4. bus arbitration timing ----
def bg(f, lanes):
    """BG, as Figures 12-4 and 12-5 both draw it: sampled negated at the
    first reference edge and asserted at the third, either level between."""
    f.level('BG', [(-0.43, 1), (0.44, 0), (4.44, 1)], start=0, label='BG',
            lanes=lanes)
    f.alt('BG', 0.44, 3.56, level=1)


def fig4():
    f = Fig("Figure 12-4. Bus Arbitration Timing - M68060", states=7,
            labels=NOLABELS(7), trail=1.2)
    clocks(f, bclk=[(0, 1), (1, 0), (4, 1), (5, 0), (6, 1)],
           clken=[(-0.44, 0), (0.44, 1), (3.56, 0), (4.44, 1), (5.56, 0), (6.44, 1)])
    f.bus('ATTR', [(0, 'v'), (0.42, 'z'), (6.55, 'v')], label=ATTR, lanes=2)
    f.level('TS', [(0.45, None), (4.45, 0), (6.42, 1)], label='TS', lanes=2)
    f.level('TIP', [(0.42, 1), (2.45, None), (4.45, 0)], start=0, label='TIP', lanes=2)
    f.level('LOCK', [(0.42, 1), (4.46, None), (6.55, 1)], start=0,
            label='LOCK, LOCKE', lanes=2)
    f.level('BB', [(0.42, 1), (2.45, None), (4.45, 0)], start=0, label='BB (OUT)',
            lanes=2)
    f.bus('D', [(0, 'v'), (0.42, 'z')], label='D31-D0 (OUT)|(WRITE)', lanes=2)
    bg(f, 1)

    f.span('CLKEN', 0, 0, 0.49, '38', 'outR')
    f.span('CLKEN', 0, 6, 6.58, '11a', 'outL')
    f.span('ATTR', 0, 0, 0.39, '12', 'outR')
    f.span('ATTR', 1, 0, 0.44, '60', 'outR')
    f.span('ATTR', 1, 4, 4.47, '13', 'outR')
    f.span('TS', 0, 0, 0.49, '38', 'outR')
    f.span('TS', 0, 6, 6.38, '60', 'outR')
    f.span('TS', 1, 2, 2.44, '12', 'outL')
    f.span('TS', 1, 4, 4.47, '14', 'outR')
    f.span('TIP', 0, 0, 0.38, '12', 'outL')
    f.span('TIP', 0, 2, 2.49, '39', 'outR')
    f.span('TIP', 1, 4, 4.44, '12', 'outL')
    f.span('TIP', 1, 6, 6.58, '11a', 'outL')
    f.span('LOCK', 0, 0, 0.38, '12', 'outL')
    f.span('LOCK', 0, 4, 4.49, '38', 'outR')
    f.span('LOCK', 1, 2, 2.44, '12', 'outL')
    f.span('LOCK', 1, 4, 4.47, '40a', 'outR')
    f.span('BB', 0, 0, 0.38, '12', 'outL')
    f.span('BB', 0, 2, 2.49, '39', 'outR')
    f.span('BB', 1, 0, 0.49, '21', 'outR')
    f.span('D', 0, 0, 0.39, '19', 'outR')
    f.span('D', 1, -0.40, 0, '41b', 'outR')
    f.span('D', 1, 3.60, 4, '41b', 'outR')
    f.span('BG', 0, 0, 0.38, '42b', 'outL')
    f.span('BG', 0, 4, 4.38, '42b', 'outL')
    return f


def fig5():
    f = Fig("Figure 12-5. Bus Arbitration Timing (Continued) - M68060", states=7,
            labels=NOLABELS(7), lead=1.2, trail=1.2)
    clocks(f)
    f.bus('ATTR', [(0, 'v'), (0.46, 'z'), (6.58, 'v')], label=ATTR, lanes=2)
    f.level('TS', [(0.49, None), (4.49, 0), (6.46, 1)], label='TS', lanes=2)
    f.level('SAS', [(0.46, 1), (2.49, None), (6.58, 1)], start=0, label='SAS', lanes=2)
    f.level('LOCK', [(0.46, 1), (2.49, None), (6.58, 1)], start=0,
            label='LOCK, LOCKE', lanes=2)
    f.bus('D', [(0, 'v'), (0.46, 'z')], label='D31-D0 (OUT)|(WRITE)', lanes=2)
    f.level('BR', [(2.46, 0), (4.46, 1)], label='BR', lanes=2)
    bg(f, 2)
    f.bus('BGR', [(0, 'z'), (-0.42, 'v'), (0.49, 'v')], label='BGR', lanes=2)
    f.level('BTT', [(2.49, 0), (4.46, 1), (6.49, None)], start=None,
            label='BTT (OUT)', lanes=1)

    f.span('CLKEN', 0, 0, 0.52, '38', 'outR')
    f.span('CLKEN', 0, 6, 6.61, '11a', 'outL')
    f.span('ATTR', 0, 0, 0.43, '12', 'outR')
    f.span('ATTR', 1, 0, 0.47, '60', 'outR')
    f.span('ATTR', 1, 4, 4.51, '13', 'outR')
    f.span('TS', 0, 0, 0.52, '38', 'outR')
    f.span('TS', 0, 6, 6.41, '60', 'outR')
    f.span('TS', 1, 2, 2.47, '58', 'outL')
    f.span('TS', 1, 6, 6.61, '57', 'outL')
    f.span('SAS', 0, 0, 0.41, '58', 'outL')
    f.span('SAS', 0, 2, 2.52, '59', 'outR')
    f.span('SAS', 1, 2, 2.47, '12', 'outL')
    f.span('SAS', 1, 6, 6.61, '11a', 'outL')
    f.span('LOCK', 0, 0, 0.41, '12', 'outL')
    f.span('LOCK', 0, 2, 2.52, '38', 'outR')
    f.span('LOCK', 1, 0, 0.52, '21', 'outR')
    f.span('D', 0, 0, 0.43, '19', 'outR')
    f.span('D', 1, 2, 2.51, '40', 'outL')
    f.span('BR', 0, 4, 4.41, '12', 'outR')
    f.span('BR', 1, -0.37, 0, '41b', 'outR')
    f.span('BR', 1, 3.63, 4, '41b', 'outR')
    f.span('BG', 0, 0, 0.41, '42b', 'outL')
    f.span('BG', 0, 4, 4.41, '42b', 'outL')
    f.span('BG', 1, -0.39, 0, '41f', 'outL')
    f.span('BGR', 0, 0, 0.43, '42f', 'outR')
    f.span('BGR', 1, 6, 6.47, '62', 'outR')
    f.span('BTT', 0, 2, 2.51, '61', 'outL')
    f.span('BTT', 0, 4, 4.41, '62', 'outR')
    f.span('BTT', 0, 6, 6.52, '63', 'outR')
    return f


# --------------------------------------------------- 12-6. CLA timing ----
def fig6():
    f = Fig("Figure 12-6. CLA Timing - M68060", states=7,
            labels=NOLABELS(7), trail=1.3)
    clocks(f)
    f.bus('ATTR', [(0, 'v'), (0.47, 'v')], label=ATTR, lanes=1)
    f.level('TS', [(0.40, 0), (2.40, 1)], label='TS', lanes=2)
    f.level('TIP', [(0.40, 0)], label='TIP', lanes=1)
    f.bus('A3', [(0, 'v'), (0.47, 'v'), (4.47, 'v')], label='A3-A2', lanes=2)
    f.level('CLA', [(3.53, 0), (4.40, 1), (6.40, 0)], label='CLA', lanes=1)
    f.alt('CLA', 4.40, 5.53, level=0)

    f.span('CLKEN', 0, 0, 0.56, '11', 'outL')
    f.span('ATTR', 0, 0, 0.45, '13', 'outL')
    f.span('TS', 0, 2, 2.36, '60', 'outR')
    f.span('TS', 1, 0, 0.45, '14', 'outL')
    f.span('TIP', 0, 0, 0.56, '11', 'outL')
    f.span('TIP', 0, 4, 4.37, '12', 'outL')
    f.span('A3', 0, 4, 4.56, '11', 'outR')
    f.span('A3', 1, 3.57, 4, '64', 'outL')
    f.span('A3', 1, 5.57, 6, '64', 'outR')
    f.span('CLA', 0, 4, 4.36, '65', 'outL')
    f.span('CLA', 0, 6, 6.36, '65', 'outR')
    return f


# ------------------------------------------------- 12-7. snoop timing ----
def fig7():
    f = Fig("Figure 12-7. Snoop Timing - M68060", states=3,
            labels=NOLABELS(3), lead=1.6, trail=1.4)
    clocks(f, bclk=[(0, 1), (1, 0), (2, 1)],
           clken=[(-0.47, 0), (0.47, 1), (1.53, 0), (2.47, 1)])
    f.bus('A', [(0, 'v'), (-0.55, 'v'), (2.36, 'z')], label='A31-A0', lanes=2)
    f.bus('TT1', [(0, 'v'), (-0.55, 'v'), (0.54, 'v')], label='TT1 (IN)', lanes=2)
    f.bus('SNOOP', [(0, 'v'), (-0.55, 'v'), (0.54, 'v')], label='SNOOP', lanes=2)
    f.level('TS', [(-0.47, 0), (0.47, 1)], label='TS (IN)', lanes=1)

    f.span('CLKEN', 0, -0.44, 0, '44a', 'outL')
    f.span('A', 0, 2, 2.34, '45a', 'outR')
    f.span('A', 1, -0.44, 0, '44c', 'outL')
    f.span('TT1', 0, 0, 0.44, '45c', 'outR')
    f.span('TT1', 1, -0.44, 0, '44e', 'outL')
    f.span('SNOOP', 0, 0, 0.44, '45e', 'outR')
    f.span('SNOOP', 1, -0.42, 0, '46', 'outR')
    f.span('TS', 0, 0, 0.42, '47', 'outL')
    return f


# ------------------------------------------- 12-8. other signals timing ----
def fig8():
    f = Fig("Figure 12-8. Other Signals Timing - M68060", states=5,
            labels=NOLABELS(5), trail=1.2)
    clocks(f, clken=[(-0.44, 0), (0.44, 1), (1.53, 0), (2.41, 1), (3.69, 0),
                     (4.44, 1)], order=('CLK', 'CLKEN', 'BCLK'),
           lanes={'CLKEN': 0, 'BCLK': 1})
    f.level('RSTI', [(1.56, 0), (4.44, 1)], label='RSTI', lanes=2)
    f.bus('CDIS', [(0, 'v'), (1.48, 'v'), (2.48, 'v')], label='CDIS, MDIS', lanes=2)
    f.bus('BB', [(0, 'v'), (1.48, 'v'), (2.48, 'v'), (4.45, 'z')], label='BB (IN)',
          lanes=2)
    f.bus('BTT', [(0, 'v'), (1.48, 'v'), (2.48, 'v')], label='BTT (IN)', lanes=2)
    # timed from CLK, not BCLK: the source draws these under a CLK row of
    # their own
    f.level('IPEND', [(2.44, 0), (4.44, 1)], label='IPEND', lanes=2)
    f.level('RSTO', [(2.44, 0), (4.44, 1)], label='RSTO', lanes=2)
    f.bus('PST', [(0, 'v'), (0.5, 'v'), (2.5, 'v'), (4.5, 'v')], label='PST4-PST0',
          lanes=2)
    f.bus('IPL', [(0, 'v'), (1.5, 'v'), (2.5, 'v')], label='IPL2-IPL0', lanes=1)

    f.span('BCLK', 0, 1.61, 2, '51', 'outR')
    f.span('RSTI', 0, 4, 4.39, '52', 'outR')
    f.span('RSTI', 1, 1.57, 2, '41c', 'outL')
    f.span('CDIS', 0, 2, 2.39, '42c', 'outR')
    f.span('CDIS', 1, 1.57, 2, '41a', 'outL')
    f.span('CDIS', 1, 4, 4.48, '49', 'outR')
    f.span('BB', 0, 2, 2.39, '42a', 'outR')
    f.span('BB', 1, 1.57, 2, '41e', 'outL')
    f.span('BTT', 0, 2, 2.39, '42e', 'outR')
    f.span('BTT', 1, 2, 2.48, '50', 'outL')
    f.span('IPEND', 0, 4, 4.39, '12', 'outR')
    f.span('IPEND', 1, 2, 2.48, '50', 'outL')
    f.span('RSTO', 0, 4, 4.39, '12', 'outR')
    f.span('RSTO', 1, 2, 2.59, '50', 'outL')
    f.span('PST', 0, 4, 4.41, '12', 'outR')
    f.span('PST', 1, 1.59, 2, '41d', 'outL')
    f.span('IPL', 0, 2, 2.41, '42d', 'outR')
    return f


FIGURES = {
    1: (fig1, 'figure-12-01-clock-input-timing.svg'),
    2: (fig2, 'figure-12-02-reset-configuration-timing.svg'),
    3: (fig3, 'figure-12-03-read-write-timing.svg'),
    4: (fig4, 'figure-12-04-bus-arbitration-timing.svg'),
    5: (fig5, 'figure-12-05-bus-arbitration-timing-continued.svg'),
    6: (fig6, 'figure-12-06-cla-timing.svg'),
    7: (fig7, 'figure-12-07-snoop-timing.svg'),
    8: (fig8, 'figure-12-08-other-signals-timing.svg'),
}


def main(which):
    for n in which or sorted(FIGURES):
        make, name = FIGURES[n]
        make().write(os.path.join(HERE, name))
        print(name)


if __name__ == '__main__':
    main([int(a) for a in sys.argv[1:]])
