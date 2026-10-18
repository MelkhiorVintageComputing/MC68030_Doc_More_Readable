#!/usr/bin/env python3
"""Generate the redrawn M68040 bus timing figures as SVG.

Figures 11-3 to 11-7 of MC68040UM.pdf. Each appendix repeats them for its own
part - Figures A-5 to A-9, B-8 to B-12 and C-13 to C-17 - with the same
signals and the same callouts, so one drawing serves all four devices; the
markdown pages carry each device's limits beside it.

Where the numbers come from
---------------------------
Everything in these figures is timed from BCLK. Each page was rendered at
300 dpi, the BCLK rising edges were located by scanning the clock's rails -
they fall on an exact grid, 36 points per half period on four of the five
pages and 33.8 on Figure 11-5 - and the figure's own thin reference lines
were taken as the edges themselves. The unit of time below is half a BCLK
period: BCLK rises at 0, 2, 4 ... and falls at 1, 3, 5, which is the
convention timingsvg's clock already has.

The two-level signals were measured by scanning their rails against that
grid; the buses, which are drawn as converging rails crossed by callout
leaders, were read by eye against the same grid at 300 dpi. Everything is
rounded to a hundredth of a half period. Placement in the source is
schematic - nothing is to scale - and so it is here: read the ordering and
what each callout measures from the drawing, and the numbers from
ac-electrical-specifications.csv.

Two simplifications, both noted on the figure pages. In Figure 11-4 the
source draws LOCK and LOCKE, once the processor takes the bus back, as two
rails - driven, either level; the engine can only draw that on a bus row, so
they are drawn driven high. In Figure 11-7 the source breaks RSTO and RSTI
with a "time passes" mark; the engine's break mark runs the full height of
the figure, which would claim the other signals break too, so it is left
off.

    python3 make-figure-svg.py          # write every figure
    python3 make-figure-svg.py 3 5      # only figures 11-3 and 11-5
"""
import os
import sys

from timingsvg import Fig

HERE = os.path.dirname(os.path.abspath(__file__))

NOLABELS = lambda n: [''] * n
ATTR = "TRANSFER|ATTRIBUTES"


# ------------------------------------------------- 11-3. read/write timing ----
A_VALID, A_NEXT = 0.70, 4.68
TS_ON, TS_OFF = 0.70, 2.65
TIP_ON, TIP_OFF = 0.70, 4.68
DIN_VALID, DIN_Z = 3.50, 4.28
DOUT_VALID, DOUT_Z = 2.70, 4.68
ACK_ON, ACK_OFF = 3.40, 4.30


def fig3():
    f = Fig("Figure 11-3. Read/Write Timing - M68040", states=6,
            labels=NOLABELS(6), trail=0.6)
    f.clock("BCLK", label="BCLK", lanes=1)
    f.bus("A", [(0, "v"), (A_VALID, "v"), (A_NEXT, "v")], label="A31-A0", lanes=0)
    f.bus("ATTR", [(0, "v"), (A_VALID, "v"), (A_NEXT, "v")], label=ATTR, lanes=1)
    f.level("TS", [(TS_ON, 0), (TS_OFF, 1), (A_NEXT, 0)], label="TS", lanes=1)
    f.level("TIP", [(TIP_ON, 0), (TIP_OFF, 1)], label="TIP", lanes=2)
    f.bus("DIN", [(0, "z"), (DIN_VALID, "v"), (DIN_Z, "z")],
          label="D31-D0 IN|(READ)", lanes=2)
    f.bus("DOUT", [(0, "z"), (DOUT_VALID, "v"), (DOUT_Z, "z")],
          label="D31-D0 OUT|(WRITE)", lanes=2)
    f.level("TA", [(ACK_ON, 0), (ACK_OFF, 1)], label="TA", lanes=1)
    for sig in ("TEA", "TCI", "TBI"):
        f.level(sig, [(ACK_ON, 0), (ACK_OFF, 1)], label=sig, lanes=0)
    f.level("AVEC", [(ACK_ON, 0), (ACK_OFF, 1)], label="AVEC", lanes=2)

    f.span("BCLK", 0, 0, A_VALID, "11", "outL")
    f.span("BCLK", 0, 4, A_NEXT, "12", "outR")
    f.span("ATTR", 0, 0, TS_ON, "13", "outL")
    f.span("ATTR", 0, 2, TS_OFF, "12", "outR")
    f.span("TS", 0, 0, TIP_ON, "14", "outL")
    f.span("TIP", 0, 4, TIP_OFF, "12", "outR")
    f.span("TIP", 1, DIN_VALID, 4, "15", "outL")
    f.span("DIN", 0, 4, DIN_Z, "16", "outR")
    f.span("DIN", 0, 2, DOUT_VALID, "18", "outL")
    f.span("DIN", 1, 4, DOUT_Z, "21", "outR")
    f.span("DOUT", 0, 2, DOUT_VALID, "20", "outL")
    f.span("DOUT", 0, 4, DOUT_Z, "19", "outR")
    f.span("DOUT", 1, ACK_ON, 4, "22", "outL")
    f.span("TA", 0, 4, ACK_OFF, "23", "outR")
    f.span("AVEC", 0, ACK_ON, 4, "24", "outL")
    f.span("AVEC", 1, 4, ACK_OFF, "25", "outR")
    return f


# ---------------------------------------------- 11-4. bus arbitration timing ----
REL = 0.66            # the processor lets go of the bus
NEG_PULSE = 0.63      # TIP and BB are driven high (negated) first...
FLOAT = 1.26          # ...and released one half period later
LOCK_FLOAT = 1.53
BACK = 4.68           # and takes the bus back
BR_ON, BR_OFF = 2.72, 4.47
BG_ON, BG_OFF = 3.65, 6.37
MI_ON, MI_OFF = 0.70, 4.69


def fig4():
    f = Fig("Figure 11-4. Bus Arbitration Timing - M68040", states=7,
            labels=NOLABELS(7), trail=0.5)
    f.clock("BCLK", label="BCLK", lanes=1)
    f.bus("A", [(0, "v"), (REL, "z"), (BACK, "v")], label="A31-A0", lanes=0)
    f.bus("ATTR", [(0, "v"), (REL, "z"), (BACK, "v")], label=ATTR, lanes=0)
    f.level("LOCK", [(NEG_PULSE, 1), (LOCK_FLOAT, None), (BACK, 1)], start=0,
            label="LOCK, LOCKE", lanes=1)
    f.level("TS", [(REL, None), (BACK, 0)], label="TS", lanes=2)
    f.level("TIP", [(NEG_PULSE, 1), (FLOAT, None), (BACK, 0)], start=0,
            label="TIP", lanes=2)
    f.bus("D", [(0, "v"), (REL, "z")], label="D31-D0 OUT|(WRITE)", lanes=1)
    f.level("BR", [(BR_ON, 0), (BR_OFF, 1)], label="BR", lanes=2)
    f.level("BG", [(BG_ON, 0), (BG_OFF, 1)], label="BG", lanes=2)
    f.level("BB", [(NEG_PULSE, 1), (FLOAT, None), (BACK, 0)], start=0,
            label="BB OUT", lanes=2)
    f.level("MI", [(MI_ON, 0), (MI_OFF, 1)], label="MI", lanes=1)

    f.span("BCLK", 0, 0, REL, "38", "outL")
    f.span("BCLK", 0, 4, BACK, "11", "outR")
    f.span("LOCK", 0, 4, BACK, "13", "outR")
    f.span("TS", 0, 0, NEG_PULSE, "12", "outL")
    f.span("TS", 1, 0, FLOAT, "39", "in")
    f.span("TS", 1, 4, BACK, "14", "outR")
    f.span("TIP", 0, 0, REL, "21", "outL")
    f.span("TIP", 1, 4, BACK, "20", "outR")
    f.span("D", 0, 2, BR_ON, "40", "outL")
    f.span("D", 0, 4, BR_OFF, "12", "outR")
    f.span("BR", 0, BG_ON, 4, "41", "outL")
    f.span("BR", 1, 6, BG_OFF, "42", "outR")
    f.span("BG", 0, 0, NEG_PULSE, "12", "outL")
    f.span("BG", 1, 0, FLOAT, "39", "in")
    f.span("BG", 1, 4, BACK, "40", "outR")
    f.span("BB", 0, 0, MI_ON, "43", "outL")
    f.span("BB", 0, 4, BACK, "20", "outR")
    f.span("BB", 1, 4, MI_OFF, "12", "outR")
    return f


# ---------------------------------------------------- 11-5. snoop hit timing ----
SN_VALID, SN_END = 0.68, 8.60
SN_TS_ON, SN_TS_OFF = 0.67, 2.62
SN_MI = 0.67
HIT_DIN, HIT_DIN_Z = 3.45, 8.20
HIT_DOUT = 6.68
HIT_TA_ON, HIT_TA_OFF, HIT_TA_Z = 6.68, 8.60, 9.20
SN_BB_ON, SN_BB_OFF, SN_BB_Z = 0.65, 8.60, 10.45


def snoop_inputs(f, end):
    f.bus("A", [(0, "z"), (SN_VALID, "v"), (end, "z")], label="A31-A0 IN", lanes=1)
    f.bus("ATTR", [(0, "z"), (SN_VALID, "v"), (end, "z")],
          label="SIZx, TTx,|R/W IN", lanes=0)
    f.bus("SC", [(0, "z"), (SN_VALID, "v"), (end, "z")], label="SC1, SC0", lanes=1)
    f.level("TS", [(SN_TS_ON, 0), (SN_TS_OFF, 1)], label="TS IN", lanes=1)


def fig5():
    f = Fig("Figure 11-5. Snoop Hit Timing - M68040", states=11,
            labels=NOLABELS(11), trail=0.5)
    f.clock("BCLK", label="BCLK", lanes=1)
    snoop_inputs(f, SN_END)
    f.level("MI", [(SN_MI, 0)], label="MI", lanes=2)
    f.bus("DIN", [(0, "z"), (HIT_DIN, "v"), (HIT_DIN_Z, "z")],
          label="D31-D0 IN|(ALT. MASTER|WRITE)", lanes=2)
    f.bus("DOUT", [(0, "z"), (HIT_DOUT, "v"), (SN_END, "z")],
          label="D31-D0 OUT|(ALT. MASTER|READ)", lanes=2)
    f.level("TA", [(HIT_TA_ON, 0), (HIT_TA_OFF, 1), (HIT_TA_Z, None)],
            start=None, label="TA OUT", lanes=2)
    f.level("BB", [(SN_BB_ON, 0), (SN_BB_OFF, 1), (SN_BB_Z, None)],
            label="BB IN", lanes=1)

    f.span("BCLK", 0, SN_VALID, 2, "44", "in")
    f.span("BCLK", 0, 8, SN_END, "45", "outR")
    f.span("SC", 0, SN_VALID, 2, "46", "in")
    f.span("TS", 0, 0, SN_MI, "12", "outR")
    f.span("TS", 0, 2, SN_TS_OFF, "47", "outR")
    f.span("MI", 0, 0, SN_MI, "43", "outL")
    f.span("MI", 1, HIT_DIN, 4, "15", "outL")
    f.span("MI", 1, 8, HIT_DIN_Z, "16", "outR")
    f.span("DIN", 0, 6, HIT_DOUT, "18", "outL")
    f.span("DIN", 0, 8, SN_END, "21", "outR")
    f.span("DIN", 1, 8, SN_END, "19", "outR")
    f.span("DOUT", 0, 6, HIT_DOUT, "20", "outL")
    f.span("DOUT", 0, 8, HIT_TA_Z, "39", "in")
    f.span("DOUT", 1, 8, HIT_TA_OFF, "12", "outR")
    f.span("TA", 0, 6, HIT_TA_ON, "48", "outL")
    f.span("TA", 0, 8, SN_BB_OFF, "42", "outR")
    f.span("TA", 1, 10, SN_BB_Z, "49", "outR")
    f.span("BB", 0, SN_BB_ON, 2, "41", "in")
    return f


# --------------------------------------------------- 11-6. snoop miss timing ----
MISS_END = 6.60
MISS_MI_OFF = 4.65
MISS_ACK_ON, MISS_ACK_OFF = 5.38, 6.27


def fig6():
    f = Fig("Figure 11-6. Snoop Miss Timing - M68040", states=8,
            labels=NOLABELS(8), trail=0.5)
    f.clock("BCLK", label="BCLK", lanes=1)
    snoop_inputs(f, MISS_END)
    f.level("MI", [(SN_MI, 0), (MISS_MI_OFF, 1)], label="MI", lanes=3)
    for sig in ("TA", "TEA"):
        f.level(sig, [(MISS_ACK_ON, 0), (MISS_ACK_OFF, 1)], label=sig, lanes=0)
    f.level("TBI", [(MISS_ACK_ON, 0), (MISS_ACK_OFF, 1)], label="TBI", lanes=0)
    f.level("BB", [(SN_BB_ON, 0), (MISS_END, 1)], label="BB IN", lanes=1)

    f.span("BCLK", 0, SN_VALID, 2, "44", "in")
    f.span("BCLK", 0, 6, MISS_END, "45", "outR")
    f.span("SC", 0, SN_VALID, 2, "46", "in")
    f.span("TS", 0, 0, SN_MI, "43", "outL")
    f.span("TS", 0, 2, SN_TS_OFF, "47", "outR")
    f.span("TS", 0, 4, MISS_MI_OFF, "43", "outR")
    f.span("MI", 0, 4, MISS_MI_OFF, "12", "outR")
    f.span("MI", 1, MISS_ACK_ON, 6, "22", "outL")
    f.span("MI", 2, 6, MISS_ACK_OFF, "23", "outR")
    f.span("BB", 0, SN_BB_ON, 2, "41", "in")
    f.span("BB", 0, 6, MISS_END, "42", "outR")
    return f


# ------------------------------------------------- 11-7. other signal timing ----
OUT_ON, OUT_OFF = 2.65, 4.75
DIS_ON, DIS_OFF = 1.38, 4.38
IPL_A, IPL_B = 1.38, 2.35
RSTI_ON, RSTI_OFF = 1.50, 4.12
MODE_A, MODE_B = 3.65, 4.50


def fig7():
    f = Fig("Figure 11-7. Other Signal Timing - M68040", states=6,
            labels=NOLABELS(6), trail=0.5)
    f.clock("BCLK", label="BCLK", lanes=1)
    f.level("IPEND", [(OUT_ON, 0), (OUT_OFF, 1)], label="IPEND", lanes=0)
    f.level("RSTO", [(OUT_ON, 0), (OUT_OFF, 1)], label="RSTO", lanes=0)
    f.bus("PST", [(0, "v"), (OUT_ON, "v")], label="PST3-PST0", lanes=1)
    f.level("CDIS", [(DIS_ON, 0), (DIS_OFF, 1)], label="CDIS", lanes=1)
    f.level("MDIS", [(DIS_ON, 0), (DIS_OFF, 1)], label="MDIS", lanes=2)
    f.bus("IPL", [(0, "v"), (IPL_A, "v"), (IPL_B, "v")], label="IPL2-IPL0", lanes=2)
    f.level("RSTI", [(RSTI_ON, 0), (RSTI_OFF, 1)], label="RSTI", lanes=2)
    f.bus("MODE", [(0, "v"), (MODE_A, "v"), (MODE_B, "v")],
          label="CDIS, MDIS,|IPL2-IPL0", lanes=1)

    f.span("BCLK", 0, 2, OUT_ON, "50", "outL")
    f.span("BCLK", 0, 4, OUT_OFF, "12", "outR")
    f.span("PST", 0, 2, OUT_ON, "12", "outL")
    f.span("PST", 0, 4, DIS_OFF, "42", "outR")
    f.span("CDIS", 0, DIS_ON, 2, "41", "outL")
    f.span("MDIS", 0, DIS_ON, 2, "41", "outL")
    f.span("MDIS", 1, IPL_A, 2, "41", "outL")
    f.span("IPL", 0, 2, IPL_B, "42", "outR")
    f.span("IPL", 1, RSTI_ON, 2, "51", "outL")
    f.span("RSTI", 0, 4, RSTI_OFF, "52", "outR")
    f.span("RSTI", 1, MODE_A, RSTI_OFF, "53", "outL")
    f.span("MODE", 0, RSTI_OFF, MODE_B, "54", "outR")
    return f


FIGURES = {
    3: ('figure-11-03-read-write-timing.svg', fig3),
    4: ('figure-11-04-bus-arbitration-timing.svg', fig4),
    5: ('figure-11-05-snoop-hit-timing.svg', fig5),
    6: ('figure-11-06-snoop-miss-timing.svg', fig6),
    7: ('figure-11-07-other-signal-timing.svg', fig7),
}


def main(which):
    for key in sorted(which or FIGURES):
        name, build = FIGURES[key]
        path = os.path.join(HERE, name)
        build().write(path)
        print('%-44s %d bytes' % (name + ':', os.path.getsize(path)))


if __name__ == '__main__':
    main([int(a) for a in sys.argv[1:]])
