#!/usr/bin/env python3
"""Generate the redrawn MC68851 timing figures as SVG.

Figures 12-3 to 12-11 of MC68851_PMMU_Users_Manual_3ed_1988.pdf are the
manual's nine foldouts (PDF pages 337 to 353, one per sheet, each followed by
a blank back), and Figure 12-2, the clock input diagram, is on PDF page 247.
They are redrawn so that they can be read at any size and so that GitHub will
show them: the scan is a bitmap a browser will not zoom, and markdown strips
inline SVG, so a referenced .svg file is the only form that works.

Where the numbers come from
---------------------------
The scan has no vector paths, so every edge was measured off a 300 dpi
rendering. On each sheet the CLOCK row gives the time base: its rising and
falling edges were located mechanically (the midpoint between the last column
on one rail and the first on the other) and every other position is read
against them, piecewise between consecutive edges, so the unit of time is one
bus state and the state boundaries fall on whole numbers. Each signal's rail
changes were located the same way, then checked by eye on the rendering with
the state grid drawn over it, and rounded to a twentieth of a state. Callout
ends are the reference lines the source draws, read against the same grid.

The source is schematic - the edges are drawn as ramps and nothing is to
scale - so read the ordering and what each callout measures from the picture,
and the numbers from ac-electrical-specifications.csv.

Line weight
-----------
The foldouts draw who drives each signal by the weight of its line: heavy for
the MC68851, medium for the main processor, light for "an external device or
alternate bus master", and the clock "always ... with a normal width line".
That is kept, with the same three weights and the same key under every figure.
timingsvg.py (shared, unchanged, with the other manuals) draws one weight; the
subclass below tags each row's paths and adds the other two to the stylesheet.

    python3 make-figure-svg.py          # write every figure
    python3 make-figure-svg.py 3 5      # only figures 12-3 and 12-5
"""
import os
import re
import sys

from timingsvg import Fig, AMP, LABEL_W, LEAD, R, SLOPE, W, esc

HERE = os.path.dirname(os.path.abspath(__file__))

WEIGHT = {'m': 'wm', 'p': 'wp', 'x': 'wx'}   # MC68851, processor, external
KEY = [('m', 'Driven by the MC68851'), ('p', 'Driven by the main processor'),
       ('x', 'Driven by an external device or alternate bus master')]


class F(Fig):
    """Fig with the foldouts' three line weights and their key."""

    def __init__(self, *a, key=True, **k):
        super().__init__(*a, **k)
        self.key = key

    def clock(self, name='CLK', label=None, lanes=1):
        """timingsvg's clock draws two edges past the right margin and then
        doubles back; these figures end close to an edge, so stop at it."""
        n0 = len(self.parts)
        super().clock(name, label, lanes)
        r = self.rows[name]
        hi, lo = r['top'], r['top'] + AMP
        x1 = self.x(self.states + self.trail)
        d = ['M %.1f,%.1f' % (self.x(-self.lead), lo)]
        lvl = lo
        for st in range(0, self.states + 2):
            a = self.x(st)
            if a - SLOPE / 2 >= x1:
                break
            want = hi if st % 2 == 0 else lo
            if a + SLOPE / 2 > x1:     # an edge cut by the margin
                frac = (x1 - (a - SLOPE / 2)) / SLOPE
                d.append('L %.1f,%.1f L %.1f,%.1f' % (a - SLOPE / 2, lvl, x1, lvl + (want - lvl) * frac))
                lvl = None
                break
            d.append('L %.1f,%.1f L %.1f,%.1f' % (a - SLOPE / 2, lvl, a + SLOPE / 2, want))
            lvl = want
        if lvl is not None:
            d.append('L %.1f,%.1f' % (x1, lvl))
        self.parts[n0] = '<path class="w" d="%s"/>' % ' '.join(d)
        return self

    def _tag(self, n0, drive, name):
        """Give the paths a row just drew its driver's weight - except the
        high-impedance stretches on the middle rail, which nobody drives and
        the source draws light whatever the row."""
        mid = self.rows[name]['top'] + AMP / 2
        on_mid = lambda y: abs(float(y) - mid) < 0.05
        out = []
        for part in self.parts[n0:]:
            m = re.match(r'<line class="w" x1="[\d.]+" y1="([\d.]+)" x2="[\d.]+" y2="([\d.]+)"/>', part)
            if m:
                cls = 'wx' if on_mid(m.group(1)) and on_mid(m.group(2)) else WEIGHT[drive]
                out.append(part.replace('class="w"', 'class="w %s"' % cls))
                continue
            m = re.match(r'<path class="w" d="([^"]*)"/>', part)
            if not m or 'M' in m.group(1)[1:]:
                out.append(part.replace('class="w"', 'class="w %s"' % WEIGHT[drive]))
                continue
            pts = re.findall(r'([\d.]+),([\d.]+)', m.group(1))
            runs = []        # [cls, [points]]
            for a, b in zip(pts, pts[1:]):
                cls = 'wx' if on_mid(a[1]) and on_mid(b[1]) else WEIGHT[drive]
                if runs and runs[-1][0] == cls:
                    runs[-1][1].append(b)
                else:
                    runs.append([cls, [a, b]])
            for cls, ps in runs:
                out.append('<path class="w %s" d="M %s,%s %s"/>' % (
                    cls, ps[0][0], ps[0][1], ' '.join('L %s,%s' % p for p in ps[1:])))
        self.parts[n0:] = out

    def level(self, name, edges, drive='x', **k):
        n0 = len(self.parts)
        super().level(name, edges, **k)
        self._tag(n0, drive, name)
        return self

    def bus(self, name, segs, drive='x', **k):
        n0 = len(self.parts)
        super().bus(name, segs, **k)
        self._tag(n0, drive, name)
        return self

    def rail(self, sig, t0, t1, level, drive='x'):
        """A second rail beside a level signal: the source draws a signal at
        both levels where it may be either (HALT after its hold time)."""
        r = self.rows[sig]
        y = r['top'] + (0 if level else AMP)
        self.parts.append('<line class="w %s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>'
                          % (WEIGHT[drive], self.x(t0), y, self.x(t1), y))
        return self

    def pulse(self, sig, t0, t1=None, drive='m'):
        """Redraw an asserted (low) stretch of a row at a heavier weight: the
        source draws BERR, HALT and LBGACK light while released and heavy
        while the MC68851 drives them low. t1=None runs to the right edge."""
        r = self.rows[sig]
        hi, lo = r['top'], r['top'] + AMP
        d = 'M %.1f,%.1f L %.1f,%.1f' % (self.x(t0) - SLOPE / 2, hi, self.x(t0) + SLOPE / 2, lo)
        if t1 is None:
            d += ' L %.1f,%.1f' % (self.x(self.states + self.trail), lo)
        else:
            d += ' L %.1f,%.1f L %.1f,%.1f' % (self.x(t1) - SLOPE / 2, lo, self.x(t1) + SLOPE / 2, hi)
        self.parts.append('<path class="w %s" d="%s"/>' % (WEIGHT[drive], d))
        return self

    def discs(self, sig, lane, t1, t2, labels, style='outL'):
        """Several specifications on one dimension, their discs side by side,
        as the source draws 12 and 12A or 93A, 93B and 97."""
        self.span(sig, lane, t1, t2, labels[0], style)
        del self.parts[-2:]                       # the span's own disc
        y, n, step = self._lane_y(sig, lane), len(labels), 2 * R + 2
        if style == 'in':
            x0 = (self.x(t1) + self.x(t2)) / 2 - (n - 1) * step / 2
        elif style == 'outL':
            x0 = self.x(t1) - LEAD - R - (n - 1) * step
        else:
            x0 = self.x(t2) + LEAD + R
        for i, text in enumerate(labels):
            self._disc(x0 + i * step, y, text)
        return self

    def twin(self, sig, lane, t1, t2, first, second, style='outL'):
        return self.discs(sig, lane, t1, t2, [first, second], style)

    def window(self, sig, t0, t1=None, drive='m'):
        """Redraw one valid stretch of a bus at a heavier weight: Figure 12-9
        draws the data the MC68851 drives heavy between lighter ones. With
        t1=None the window runs open to the right edge."""
        r = self.rows[sig]
        hi, lo, mid = r['top'], r['top'] + AMP, r['top'] + AMP / 2
        a, h = self.x(t0), SLOPE / 2
        if t1 is None:
            end = self.x(self.states + self.trail)
            d = 'M %.1f,%.1f L %.1f,%.1f L %.1f,%.1f M %.1f,%.1f L %.1f,%.1f L %.1f,%.1f' % (
                end, hi, a + h, hi, a - h, mid, end, lo, a + h, lo, a - h, mid)
        else:
            b = self.x(t1)
            d = 'M %.1f,%.1f L %.1f,%.1f L %.1f,%.1f L %.1f,%.1f L %.1f,%.1f L %.1f,%.1f Z' % (
                a - h, mid, a + h, hi, b - h, hi, b + h, mid, b - h, lo, a + h, lo)
        self.parts.append('<path class="w %s" d="%s"/>' % (WEIGHT[drive], d))
        return self

    # -- for Figure 12-11, which is drawn in another style -----------------
    def blank(self, name, label, lanes=1):
        """Reserve a row and draw nothing on it."""
        self._row(name, label, lanes)
        return self

    def square(self, name, label, lanes=0):
        """A clock with one whole cycle per unit of time and square edges,
        as Figure 12-11 draws it: high from n to n+0.5, low to n+1."""
        r = self._row(name, label, lanes)
        hi, lo = r['top'], r['top'] + AMP
        x1 = self.x(self.states + self.trail)
        d, n = ['M %.1f,%.1f' % (self.x(-self.lead), lo)], 0
        while self.x(n) < x1:
            up, dn = self.x(n), min(self.x(n + 0.5), x1)
            d.append('L %.1f,%.1f L %.1f,%.1f L %.1f,%.1f' % (up, lo, up, hi, dn, hi))
            if dn < x1:
                d.append('L %.1f,%.1f' % (dn, lo))
            n += 1
        if self.x(n - 0.5) < x1:
            d.append('L %.1f,%.1f' % (x1, lo))
        self.parts.append('<path class="w wx" d="%s"/>' % ' '.join(d))
        return self

    def hatch(self, sig, t0, t1, kind='x', drive='m', close=True):
        """A signal in an unknown state, both rails with a pattern between:
        kind 'x' is the source's chain of crossings, '/' its slanted
        hatching. close=True ends it in a wedge to the middle rail."""
        r = self.rows[sig]
        hi, lo, mid = r['top'], r['top'] + AMP, r['top'] + AMP / 2
        a, b, h = self.x(t0), self.x(t1), SLOPE / 2
        end = b - h if close else b
        d = ['M %.1f,%.1f L %.1f,%.1f M %.1f,%.1f L %.1f,%.1f' % (a, hi, end, hi, a, lo, end, lo)]
        if close:
            d.append('M %.1f,%.1f L %.1f,%.1f L %.1f,%.1f' % (end, hi, b + h, mid, end, lo))
        step = 0.3 * W
        x = a
        while x + step <= end + 0.1:
            if kind == 'x':
                d.append('M %.1f,%.1f L %.1f,%.1f M %.1f,%.1f L %.1f,%.1f'
                         % (x, hi, x + step, lo, x, lo, x + step, hi))
            else:
                d.append('M %.1f,%.1f L %.1f,%.1f' % (x, lo, x + step / 2, hi))
            x += step
        self.parts.append('<path class="w %s" d="%s"/>' % (WEIGHT[drive], ' '.join(d)))
        return self

    def tail(self, sig, t0, edges, drive='m'):
        """A row that leaves the middle rail at t0 for a level, then follows
        `edges` [(t, level)] to the right edge, as Figure 12-11's rows do
        once the reset has settled them."""
        r = self.rows[sig]
        hi, lo, mid = r['top'], r['top'] + AMP, r['top'] + AMP / 2
        h = SLOPE / 2
        lvl = hi if edges[0][1] else lo
        d = ['M %.1f,%.1f L %.1f,%.1f' % (self.x(t0) - h, mid, self.x(t0) + h, lvl)]
        for t, v in edges[1:]:
            want = mid if v is None else (hi if v else lo)
            d.append('L %.1f,%.1f L %.1f,%.1f' % (self.x(t) - h, lvl, self.x(t) + h, want))
            lvl = want
        d.append('L %.1f,%.1f' % (self.x(self.states + self.trail), lvl))
        self.parts.append('<path class="w %s" d="%s"/>' % (WEIGHT[drive], ' '.join(d)))
        return self

    def height(self):
        return self.y + (70 if self.key else 20)

    def svg(self):
        out = super().svg()
        if self.key:   # stop the state guides above the key
            out = re.sub(r'(<line class="grid" [^>]*y2=")[\d.]+"', r'\g<1>%.1f"' % (self.y - 6), out)
        out = out.replace('  </style>', """    .wm   { stroke-width:4.2; }
    .wp   { stroke-width:2.4; }
    .wx   { stroke-width:1.2; }
    .key  { fill:#111; font-size:11.5px; }
    @media (prefers-color-scheme: dark) { .key { fill:#e8e8e8; } }
  </style>""", 1)
        if self.key:
            y = self.y + 10
            key = []
            for i, (d, text) in enumerate(KEY):
                yy = y + i * 17
                key.append('  <line class="w %s" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>'
                           % (WEIGHT[d], LABEL_W - 60, yy, LABEL_W - 14, yy))
                key.append('  <text class="key" x="%.1f" y="%.1f">%s</text>'
                           % (LABEL_W, yy + 4, esc(text)))
            out = out.replace('</svg>', '\n'.join(key) + '\n</svg>')
        return out


ADDR = "PA8-PA31, A0-A7,|SIZ0/SIZ1,|FC0-FC3"
EVEN = ['S0', '', 'S2', '', 'S4', '', 'S0', '']


# ------------------------------------------ 12-2. clock input timing -----
# A single clock with no bus states to lay out against, so drawn directly,
# in the manner of the other manuals' clock figures. The 2.0 V and 0.8 V
# thresholds are the ones the source marks; its callouts are read off page
# 12-3: 1, the cycle, from one falling edge's 2.0 V point to the next; 2,
# the low pulse width, between the 0.8 V points of a falling and a rising
# edge; 3, the high pulse width, between the 2.0 V points of a rising and a
# falling edge; 4 and 5, the rise and the fall, between the thresholds.
class ClockFigure:
    TITLE = 'Figure 12-2. Clock Input Timing Diagram'
    HI, LO, V20, V08 = 170, 290, 200, 266
    WAVE = [(20, 290), (90, 290), (140, 170), (260, 170), (310, 290), (440, 290),
            (490, 170), (610, 170), (660, 290), (740, 290)]

    def cross(self, x0, x1, y0, y1, y):
        return x0 + (x1 - x0) * (y - y0) / (y1 - y0)

    def svg(self):
        r1 = self.cross(90, 140, 290, 170, self.V08), self.cross(90, 140, 290, 170, self.V20)
        f1 = self.cross(260, 310, 170, 290, self.V20), self.cross(260, 310, 170, 290, self.V08)
        r2 = self.cross(440, 490, 290, 170, self.V08), self.cross(440, 490, 290, 170, self.V20)
        f2 = self.cross(610, 660, 170, 290, self.V20), self.cross(610, 660, 170, 290, self.V08)
        out = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 440" width="760" '
               'height="440" font-family="\'DejaVu Sans\',Verdana,Arial,sans-serif" role="img" '
               'aria-label="MC68851 clock input timing diagram: trapezoidal clock waveform with '
               'the cycle time, the two pulse widths and the rise and fall times marked against '
               'the 0.8 V and 2.0 V thresholds">',
               '  <title>%s</title>' % esc(self.TITLE),
               """  <style>
    .wave { stroke:#111; stroke-width:3.2; fill:none; stroke-linejoin:round; stroke-linecap:round; }
    .cons { stroke:#111; stroke-width:0.9; fill:none; opacity:.55; }
    .tick { stroke:#111; stroke-width:1.6; fill:none; }
    .dim  { stroke:#111; stroke-width:1.4; fill:none; }
    .lbl  { fill:#111; font-size:14px; }
    .num  { fill:#111; font-size:15px; font-weight:700; text-anchor:middle; }
    .disc { stroke:#111; stroke-width:1.5; fill:#fff; }
    .ah   { fill:#111; }
    @media (prefers-color-scheme: dark) {
      .wave,.cons,.tick,.dim { stroke:#e8e8e8; }
      .lbl,.num { fill:#e8e8e8; }
      .disc { stroke:#e8e8e8; fill:#161616; }
      .ah { fill:#e8e8e8; }
    }
  </style>"""]
        cons, ticks = [], []

        def mark(x, y, upto):
            cons.append('    <line x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % (x, y, x, upto))
            ticks.append('    <line x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % (x - 7, y, x + 7, y))

        dims = []

        def arrow(x, y, d):          # d=+1 points right, -1 left
            return '  <path class="ah" d="M%.1f,%d L%.1f,%.1f L%.1f,%.1f Z"/>' % (
                x, y, x - 9 * d, y - 4.5, x - 9 * d, y + 4.5)

        def disc(x, y, n):
            return ['  <circle class="disc" cx="%.1f" cy="%d" r="15"/>' % (x, y),
                    '  <text class="num" x="%.1f" y="%d">%s</text>' % (x, y + 5, n)]

        def inside(a, b, y, n, what):
            dims.append('  <!-- %s -->' % what)
            dims.append('  <line class="dim" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % (a, y, b, y))
            dims.extend([arrow(a, y, -1), arrow(b, y, 1)] + disc((a + b) / 2, y, n))

        def outside(a, b, y, n, what):
            dims.append('  <!-- %s -->' % what)
            dims.append('  <line class="dim" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % (a - 50, y, a, y))
            dims.append('  <line class="dim" x1="%.1f" y1="%d" x2="%.1f" y2="%d"/>' % (b + 50, y, b, y))
            dims.extend([arrow(a, y, 1), arrow(b, y, -1)] + disc(b + 65, y, n))

        mark(f1[0], self.V20, 52); mark(f2[0], self.V20, 52)
        mark(f1[1], self.V08, 112); mark(r2[0], self.V08, 112)
        mark(r2[1], self.V20, 104)
        mark(r1[0], self.V08, 372); mark(r1[1], self.V20, 372)
        mark(f1[0], self.V20, 404); mark(f1[1], self.V08, 404)
        inside(f1[0], f2[0], 60, '1', '1 : cycle time, 2.0 V on one falling edge to 2.0 V on the next')
        inside(f1[1], r2[0], 112, '2', '2 : clock low pulse width, 0.8 V to 0.8 V')
        inside(r2[1], f2[0], 104 + 8, '3', '3 : clock high pulse width, 2.0 V to 2.0 V')
        outside(r1[0], r1[1], 372, '4', '4 : rise time, 0.8 V to 2.0 V')
        outside(f1[0], f1[1], 404, '5', '5 : fall time, 2.0 V to 0.8 V')
        out += ['  <g class="cons">'] + cons + ['  </g>', '  <g class="tick">'] + ticks + ['  </g>']
        out.append('  <path class="wave" d="M %s"/>' % ' L '.join('%d,%d' % p for p in self.WAVE))
        out.append('  <text class="lbl" x="%.1f" y="%d" text-anchor="end">2.0 V</text>' % (r1[1] - 14, self.V20 + 5))
        out.append('  <text class="lbl" x="%.1f" y="%d" text-anchor="end">0.8 V</text>' % (r1[0] - 14, self.V08 + 5))
        out.append('  <text class="lbl" x="%.1f" y="%d">2.0 V</text>' % (f2[0] + 14, self.V20 + 5))
        out += dims
        out.append('</svg>')
        return '\n'.join(out) + '\n'

    def write(self, path):
        open(path, 'w').write(self.svg())
        return path


def fig2():
    return ClockFigure()


# --------------------------------- 12-3. MC68851 initiated read cycle ------
def fig3():
    f = F("Figure 12-3. MC68851 Initiated Read Cycle", states=8, labels=EVEN,
          lead=0.3, trail=0.0)
    AV, PA_ON, PA_OFF, PA_Z = 0.48, 1.85, 5.55, 7.55
    RW_HI, RW_LO = 0.6, 6.95
    DB_LO, DB_HI, DB_Z = 2.28, 5.85, 7.5
    DSK1, DSK2, DSK_OFF = 2.72, 3.4, 6.05
    DIN, DIN_Z = 4.55, 6.12
    BERR_ON, BERR_OFF, HALT_OFF = 4.65, 5.95, 6.8
    AS_ON, AS_OFF = 2.15, 5.97
    f.clock('CLK', label='CLOCK', lanes=1)
    f.bus('A', [(0, 'v'), (AV, 'v'), (6.4, 'v')], drive='m', label=ADDR, lanes=1)
    f.level('RMC', [(AV, 0), (6.4, 1)], drive='m', label='RMC', lanes=1)
    f.level('CLI', [], drive='m', label='CLI', lanes=1)
    f.level('PAS', [(PA_ON, 0), (PA_OFF, 1), (PA_Z, None)], drive='m', label='PAS', lanes=1)
    f.level('DS', [(PA_ON, 0), (PA_OFF, 1), (PA_Z, None)], drive='m', label='DS', lanes=1)
    f.level('RW', [(RW_HI, 1), (RW_LO, 0)], start=0, drive='m', label='R/W', lanes=1)
    f.level('DBDIS', [(DB_LO, 0), (DB_HI, 1), (DB_Z, None)], drive='m', label='DBDIS', lanes=1)
    f.level('DSK1', [(DSK1, 0), (DSK_OFF, 1)], label='DSACKx', lanes=1)
    f.level('DSK2', [(DSK2, 0), (DSK_OFF, 1)], label='DSACKx', lanes=1)
    f.bus('D', [(0, 'z'), (DIN, 'v'), (DIN_Z, 'z')], label='DATA', lanes=1)
    f.level('BERR', [(BERR_ON, 0), (BERR_OFF, 1)], label='BERR', lanes=1)
    f.level('HALT', [(BERR_ON, 0), (HALT_OFF, 1)], label='HALT', lanes=1)
    f.rail('HALT', HALT_OFF, 8.0, 0)
    f.level('ASY', [(AS_ON, 0), (AS_OFF, 1)], label='ALL ASYNC|INPUTS', lanes=1)

    f.span('CLK', 0, 0, AV, '6', 'outR')
    f.span('CLK', 0, 6.0, 6.4, '8', 'outR')
    f.span('A', 0, 1.03, PA_ON, '9', 'in')
    f.twin('A', 0, 5.05, PA_OFF, '12', '12A', 'outL')
    f.span('A', 0, 6.05, PA_Z, '16', 'in')
    f.span('RMC', 0, AV, PA_ON, '11', 'in')
    f.span('RMC', 0, PA_OFF, 6.4, '13', 'outR')
    f.span('CLI', 0, 1.72, 1.95, '9A', 'outL')
    f.span('CLI', 0, PA_OFF, RW_LO, '17', 'in')
    f.span('PAS', 0, 0, RW_HI, '18', 'outR')
    f.span('PAS', 0, PA_ON, PA_OFF, '14', 'in')
    f.span('PAS', 0, DB_HI, RW_LO, '59', 'in')
    f.span('DS', 0, RW_HI, PA_ON, '21', 'in')
    f.span('DS', 0, 5.05, DB_HI, '41A', 'outL')
    f.span('RW', 0, RW_HI, RW_LO, '46', 'in')
    f.span('DBDIS', 0, RW_HI, DB_LO, '44', 'in')
    f.span('DBDIS', 0, DB_LO, DB_HI, '45A', 'in')
    f.span('DSK1', 0, 2.0, DB_LO, '40A', 'outL')
    f.span('DSK1', 0, DIN, 5.05, '27', 'outL')
    f.span('DSK1', 0, PA_OFF, DSK_OFF, '47B', 'outR')
    f.span('DSK2', 0, DSK1, DSK2, '31A', 'outL')
    f.span('DSK2', 0, PA_OFF, DSK_OFF, '29', 'outR')
    f.span('D', 0, DSK1, DIN, '31', 'in')
    f.span('D', 0, PA_OFF, 6.2, '29A', 'outR')
    f.span('BERR', 0, DSK1, 3.05, '47A', 'outL')
    f.span('BERR', 0, BERR_ON, 5.05, '27A', 'outL')
    f.span('HALT', 0, DSK1, BERR_ON, '48', 'in')
    f.span('HALT', 0, BERR_OFF, HALT_OFF, '60', 'outR')
    f.span('ASY', 0, AS_ON, 3.05, '47A', 'outR')
    f.span('ASY', 0, PA_OFF, AS_OFF, '47B', 'outR')
    return f


# -------------------------------- 12-4. MC68851 initiated write cycle ------
# The address row is labelled "PA0-PA31, LA0-LA8" here, against Figure
# 12-3's "PA8-PA31, A0-A7"; drawn as printed (see the figure page).
def fig4():
    f = F("Figure 12-4. MC68851 Initiated Write Cycle", states=8, labels=EVEN,
          lead=0.3, trail=0.0)
    AV, PA_ON, DS_ON, NEG, NEXT = 0.45, 1.8, 3.75, 5.5, 7.4
    RW_LO, RW_HI = 0.68, 6.85
    DB_LO, DB_HI = 1.6, 6.57
    DSK1, DSK2, DSK_OFF = 2.6, 3.3, 5.97
    DOUT, DOUT_Z = 2.4, 7.13
    ERR, AS_ON = 4.6, 2.15
    f.clock('CLK', label='CLOCK', lanes=1)
    f.bus('A', [(0, 'v'), (AV, 'v'), (6.45, 'v')], drive='m',
          label="PA0-PA31, LA0-LA8,|SIZ0/SIZ1,|FC0-FC3", lanes=1)
    f.level('RMC', [(6.3, 1)], start=0, drive='m', label='RMC', lanes=1)
    f.level('PAS', [(PA_ON, 0), (NEG, 1), (NEXT, 0)], drive='m', label='PAS', lanes=1)
    f.level('DS', [(DS_ON, 0), (NEG, 1), (NEXT, 0)], drive='m', label='DS', lanes=1)
    f.level('RW', [(RW_LO, 0), (RW_HI, 1)], drive='m', label='R/W', lanes=2)
    f.level('DBDIS', [(DB_LO, 0), (DB_HI, 1)], drive='m', label='DBDIS', lanes=2)
    f.level('DSK1', [(DSK1, 0), (DSK_OFF, 1)], label='DSACKx', lanes=1)
    f.level('DSK2', [(DSK2, 0), (DSK_OFF, 1)], label='DSACKx', lanes=1)
    f.bus('D', [(0, 'z'), (DOUT, 'v'), (DOUT_Z, 'z')], drive='m', label='DATA', lanes=1)
    f.level('BERR', [(ERR, 0)], label='BERR', lanes=1)
    f.level('HALT', [(ERR, 0)], label='HALT', lanes=1)
    f.level('ASY', [(AS_ON, 0)], label='ALL ASYNC|INPUTS', lanes=1)

    f.span('CLK', 0, 0, AV, '6', 'outR')
    f.span('CLK', 0, 6.0, 6.45, '8', 'outR')
    f.span('A', 0, 1.0, PA_ON, '9', 'in')
    f.span('A', 0, 3.0, DS_ON, '9B', 'outR')
    f.span('A', 0, NEG, 6.45, '13', 'outR')
    f.span('RMC', 0, AV, PA_ON, '11', 'outR')
    f.twin('RMC', 0, 5.05, NEG, '12', '12A', 'outR')
    f.span('PAS', 0, 0, RW_LO, '20', 'outR')
    f.span('PAS', 0, PA_ON, NEG, '14', 'in')
    f.span('PAS', 0, NEG, NEXT, '15', 'in')
    f.span('DS', 0, RW_LO, DS_ON, '22', 'in')
    f.span('DS', 0, DS_ON, NEG, '14A', 'in')
    f.span('DS', 0, NEG, DOUT_Z, '25', 'in')
    f.span('RW', 0, RW_LO, RW_HI, '46', 'in')
    f.span('RW', 1, NEG, DB_HI, '63', 'in')
    f.span('DBDIS', 0, 1.0, DB_LO, '40B', 'outL')
    f.span('DBDIS', 0, DB_LO, DB_HI, '45B', 'in')
    f.span('DBDIS', 1, NEG, DSK_OFF, '47B', 'outL')
    f.span('DSK1', 0, RW_LO, DB_LO, '44', 'in')
    f.span('DSK1', 0, DSK1, 3.05, '47A', 'outR')
    f.span('DSK1', 0, NEG, RW_HI, '17', 'outL')
    f.span('DSK2', 0, DB_LO, DOUT, '64', 'outL')
    f.span('DSK2', 0, DSK1, DSK2, '31A', 'outR')
    f.span('DSK2', 0, 6.0, DB_HI, '41B', 'outL')
    f.span('D', 0, 2.0, DOUT, '23', 'outL')
    f.span('D', 0, DOUT, DS_ON, '26', 'in')
    f.span('D', 0, 6.0, DOUT_Z, '53', 'in')
    f.span('BERR', 0, DB_LO, DOUT, '64', 'outL')
    f.span('HALT', 0, RW_LO, DOUT, '55', 'in')
    f.span('HALT', 0, DSK1, ERR, '48', 'in')
    f.span('ASY', 0, AS_ON, 3.05, '47A', 'outR')
    return f


# ------------------------------------- 12-5. synchronous mode translation ----
# Callout 120A is drawn here although Table 12-1 and the AC table cite it
# for Figure 12-7 only.
def fig5():
    f = F("Figure 12-5. Synchronous Mode Translation", states=8, labels=EVEN,
          lead=0.3, trail=0.0)
    AV, AX = 0.45, 6.37
    LAS_ON, LAS_OFF, LAS_NEXT = 1.8, 5.32, 7.38
    PV, PX = 1.88, 6.87
    PAS_ON, PAS_OFF, PAS_Z = 3.82, 6.33, 7.55
    ASY_OFF, ASY_ON = 0.14, 7.18
    ERR, CLI_ON, CLI_OFF = 4.51, 4.3, 6.64
    f.clock('CLK', label='CLOCK', lanes=1)
    f.bus('LA', [(0, 'v'), (AV, 'v'), (AX, 'v')], drive='p',
          label="LA8-LA31, FC0-FC3,|SIZ0/SIZ1,|RMC, R/W", lanes=1)
    f.level('LAS', [(LAS_ON, 0), (LAS_OFF, 1), (LAS_NEXT, 0)], drive='p', label='LAS', lanes=1)
    f.level('DSK', [(2.63, 0), (5.8, 1)], label='DSACKx', lanes=1)
    f.bus('PA', [(0, 'v'), (PV, 'v'), (PX, 'v')], drive='m', label='PA8-PA31', lanes=1)
    f.level('PAS', [(PAS_ON, 0), (PAS_OFF, 1), (PAS_Z, None)], drive='m', label='PAS', lanes=1)
    f.level('ASY', [(ASY_OFF, 1), (ASY_ON, 0)], start=0, label='ASYNC', lanes=1)
    f.level('ERR', [(ERR, 0)], label='BERR, HALT|LBRO', lanes=1)
    f.rail('ERR', ERR + 0.05, 8.0, 0, 'm')
    f.level('CLI', [(CLI_ON, 0), (CLI_OFF, 1)], drive='m', label='CLI', lanes=1)

    f.span('CLK', 0, AV, 2.0, '91', 'in')
    f.span('CLK', 0, LAS_OFF, AX, '93A', 'outL')
    f.span('LA', 0, AV, LAS_ON, '92A', 'in')
    f.span('LA', 0, LAS_ON, 3.0, '100', 'in')
    f.span('LA', 0, LAS_OFF, LAS_NEXT, '104', 'in')
    f.span('LAS', 0, LAS_ON, LAS_OFF, '103', 'in')
    f.span('LAS', 0, LAS_OFF, PAS_Z, '122', 'in')
    f.span('DSK', 0, ASY_OFF, LAS_ON, '107', 'in')
    f.span('DSK', 0, LAS_ON, PAS_ON, '117', 'in')
    f.span('DSK', 0, PAS_OFF, PX, '120A', 'outL')
    f.span('PA', 0, AV, PV, '95', 'in')
    f.span('PA', 0, PV, PAS_ON, '119', 'in')
    f.span('PA', 0, LAS_OFF, PAS_OFF, '118', 'outR')
    f.twin('PAS', 0, 3.0, PAS_ON, '115', '116', 'outL')
    f.span('PAS', 0, PAS_OFF, CLI_OFF, '129', 'outR')
    f.span('ASY', 0, PAS_ON, CLI_ON, '128', 'outR')
    f.span('ASY', 0, LAS_OFF, ASY_ON, '106', 'in')
    f.span('ERR', 0, 3.0, CLI_ON, '116A', 'in')
    f.span('CLI', 0, 3.0, ERR, '84', 'in')
    return f


# ---------------------- 12-6. logical master relinquish and retry timing ----
# A "time passes" break between the thirteenth and fourteenth states. LBGI is
# an input but is drawn at the MC68851's weight; drawn as printed. Callout 84
# is drawn here although the tables cite it for Figure 12-5 only.
def fig6():
    f = F("Figure 12-6. Logical Master Relinquish and Retry Timing Diagram",
          states=18, labels=EVEN + [''] * 10, lead=0.3, trail=-0.15)
    LAS_ON, LAS_OFF, LAS_Z = 1.7, 5.6, 7.4
    ERR, BERR_OFF, HALT_OFF = 4.1, 6.7, 10.85
    LBGACK_ON, LBGACK_OFF = 11.65, 16.1
    CLI_ON, CLI_OFF = 12.38, 15.4
    LBGI_ON, LBGI_OFF = 6.95, 13.65
    f.clock('CLK', label='CLOCK', lanes=0)
    f.bus('LA', [(0, 'v'), (0.38, 'v'), (6.4, 'z')], drive='p',
          label='LA8-LA31, FC0-FC3,|SIZ0/SIZ1,|RMC, R/W', lanes=0)
    f.level('LAS', [(LAS_ON, 0), (LAS_OFF, 1), (LAS_Z, None)], drive='p', label='LAS', lanes=0)
    f.bus('PA', [(0, 'v'), (1.98, 'v'), (12.5, 'v'), (16.7, 'v')], drive='m',
          label='PA8-PA31', lanes=0)
    f.level('PAS', [(13.45, 0), (15.2, 1)], drive='m', label='PAS', lanes=1)
    f.level('CLI', [(CLI_ON, 0), (CLI_OFF, 1)], drive='m', label='CLI', lanes=1)
    f.level('DBDIS', [(12.7, 1), (13.65, 0), (15.2, 1)], start=0, drive='m',
            label='DBDIS', lanes=1)
    f.level('BERR', [(ERR, 0), (BERR_OFF, 1)], label='BERR', lanes=1)
    f.pulse('BERR', ERR, BERR_OFF)
    f.level('HALT', [(ERR, 0), (HALT_OFF, 1)], label='HALT', lanes=1)
    f.pulse('HALT', ERR, HALT_OFF)
    f.level('LBRO', [(ERR, 0), (12.7, 1)], drive='m', label='LBRO', lanes=1)
    f.level('LBGO', [], drive='m', label='LBGO', lanes=0)
    f.level('LBRI', [], label='LBRI', lanes=1)
    f.level('LBGI', [(LBGI_ON, 0), (LBGI_OFF, 1)], drive='m', label='LBGI', lanes=0)
    f.level('LBGACK', [(LBGACK_ON, 0), (LBGACK_OFF, 1)], label='LBGACK', lanes=0)
    f.pulse('LBGACK', LBGACK_ON, LBGACK_OFF)
    f.brk(13.15)

    f.span('PAS', 0, CLI_OFF, LBGACK_OFF, '69', 'outL')
    f.span('CLI', 0, LBGACK_ON, CLI_ON, '68', 'in')
    f.span('DBDIS', 0, 3.0, ERR, '84', 'in')
    f.span('DBDIS', 0, LAS_OFF, BERR_OFF, '90', 'in')
    f.span('DBDIS', 0, LBGACK_ON, 12.7, '70', 'in')
    f.twin('BERR', 0, LAS_ON, ERR, '86A', '86B', 'in')
    f.span('BERR', 0, 11.0, LBGACK_ON, '65', 'outL')
    f.span('BERR', 0, 15.0, LBGACK_OFF, '66', 'in')
    f.span('HALT', 0, HALT_OFF, LBGACK_ON, '89', 'in')
    f.span('LBRO', 0, LBGACK_ON, 12.7, '67', 'in')
    f.span('LBRI', 0, LBGI_ON, LBGACK_ON, '77', 'in')
    return f


# ---------- 12-7. logical bus arbitration by asynchronous master timing ----
# Callout 47C has no row in the AC tables. 120A, which the tables cite for
# this figure, is not drawn on it (it is on Figure 12-5). LBGI and LBGO are
# drawn at both levels after their last edge, as here.
def fig7():
    f = F("Figure 12-7. Logical Bus Arbitration by Asynchronous Master Timing Diagram",
          states=21, labels=['S0', '', 'S2', '', 'S4'] + [''] * 16, lead=0.3, trail=-0.05)
    LAV, LAS_ON, LAS_OFF, LAS_NEXT = 12.1, 14.43, 19.3, 20.38
    PAS_ON, PAS_OFF, PX = 17.6, 19.8, 20.75
    LBGI_ON, LBGI_OFF, LBGO_ON, LBGO_OFF = 4.6, 9.9, 7.62, 10.4
    LBRI_OFF, ASY_ON, ASY_OFF = 8.97, 8.47, 19.85
    f.clock('CLK', label='CLOCK', lanes=1)
    f.bus('LA', [(0, 'v'), (0.35, 'v'), (6.37, 'z'), (LAV, 'v'), (19.98, 'z')], drive='p',
          label='LA8-LA31, A0-A7,|FC0-FC3,|SIZ0/SIZ1,|R/W, RMC', lanes=1)
    f.level('LAS', [(1.75, 0), (5.53, 1), (6.5, None), (12.02, 1), (LAS_ON, 0),
                    (LAS_OFF, 1), (LAS_NEXT, 0)], drive='p', label='LAS', lanes=1)
    f.level('DBDIS', [], start=0, drive='m', label='DBDIS', lanes=1)
    f.level('DSK', [(2.79, 0), (6.0, 1), (16.25, 0), (LAS_OFF, 1)], label='DSACKx', lanes=1)
    f.bus('PA', [(0, 'v'), (2.0, 'v'), (6.8, 'v'), (14.05, 'v'), (PX, 'v')], drive='m',
          label='PA8-PA31', lanes=1)
    f.level('PAS', [(3.82, 0), (6.3, 1), (PAS_ON, 0), (PAS_OFF, 1)], drive='m',
            label='PAS', lanes=1)
    f.level('LBRI', [(1.75, 0), (LBRI_OFF, 1)], label='LBRI', lanes=1)
    f.level('LBRO', [], drive='m', label='LBRO', lanes=1)
    f.level('LBGI', [(LBGI_ON, 0), (LBGI_OFF, 1), (12.6, 0)], drive='p', label='LBGI', lanes=1)
    f.rail('LBGI', 12.6, 20.95, 1, 'p')
    f.level('LBGO', [(LBGO_ON, 0), (LBGO_OFF, 1), (14.32, 0)], drive='m', label='LBGO', lanes=1)
    f.rail('LBGO', 14.32, 20.95, 1, 'm')
    f.level('LBGACK', [(8.33, 0), (19.7, 1)], label='LBGACK', lanes=1)
    f.level('ASY', [(ASY_ON, 0), (ASY_OFF, 1)], label='ASYNC', lanes=0)

    f.span('CLK', 0, LAS_OFF, 19.98, '93B', 'outL')
    f.span('LA', 0, LAS_ON, 15.0, '47C', 'outR')
    f.span('LA', 0, LAS_OFF, LAS_NEXT, '104A', 'outL')
    f.span('LAS', 0, LAV, LAS_ON, '92B', 'in')
    f.span('LAS', 0, LAS_ON, LAS_OFF, '103', 'in')
    f.span('DBDIS', 0, 17.0, PAS_ON, '116', 'outL')
    f.span('DSK', 0, LAV, 14.05, '95', 'in')
    f.span('DSK', 0, LAS_ON, PAS_ON, '121', 'in')
    f.span('DSK', 0, PAS_OFF, PX, '120B', 'outL')
    f.span('PA', 0, LAS_OFF, PAS_OFF, '118', 'outL')
    f.span('PAS', 0, LBRI_OFF, LBGO_OFF, '72', 'in')
    f.span('LBRI', 0, 9.0, LBGO_OFF, '66', 'in')
    f.span('LBRO', 0, LBGI_ON, LBGO_ON, '71', 'in')
    f.span('LBRO', 0, LBGI_OFF, LBGO_OFF, '75', 'outL')
    f.span('LBGI', 0, 7.0, LBGO_ON, '65', 'outL')
    f.span('LBGI', 0, LBGO_OFF, 14.32, '74', 'in')
    f.span('LBGO', 0, LBGO_ON, LBGO_OFF, '73', 'in')
    f.span('LBGACK', 0, ASY_ON, LAS_ON, '105', 'in')
    f.span('LBGACK', 0, LAS_OFF, ASY_OFF, '106', 'outL')
    return f


# ------------------------------- 12-8. physical bus arbitration timing ----
# The source's Note 1, on LAS: "This depiction of LAS is inconsistent with
# the MC68851 bus cycle depicted but is included to show signal relationships
# when the MC68851 is performing a translation."
def fig8():
    f = F("Figure 12-8. Physical Bus Arbitration Timing Diagram", states=16,
          labels=['S0', 'S1', 'S2', 'S3', 'S4', 'S5'] + [''] * 8 + ['S0', ''],
          lead=0.2, trail=-0.1)
    Z, BACK = 7.45, 14.15
    PBR_ON, PBR_OFF = 2.7, 8.27
    PBG_ON, PBG_OFF, PBG_NEXT = 7.6, 11.33, 14.8
    ACK_ON, ACK_OFF = 7.73, 13.47
    f.clock('CLK', label='CLOCK', lanes=1)
    f.bus('A', [(0, 'v'), (1.05, 'v'), (6.85, 'z'), (BACK, 'v')], drive='m',
          label='PA0-PA31, A0-A7,|R/W, SIZ0/SIZ1,|RMC', lanes=1)
    f.level('LAS', [(1.75, 0), (5.55, 1)], drive='p', label='LAS|(SEE NOTE 1)', lanes=1)
    f.level('PAS', [(3.5, 0), (6.1, 1), (7.5, None), (BACK, 1)], drive='m', label='PAS', lanes=0)
    f.level('DS', [(3.55, 0), (5.63, 1), (7.38, None), (BACK, 1)], drive='m', label='DS', lanes=0)
    f.level('RW', [(0.27, 0), (5.93, 1), (7.5, None), (BACK, 1)], drive='m', label='R/W', lanes=0)
    f.level('DSK', [(3.3, 0), (6.0, 1)], label='DSACKx', lanes=0)
    f.level('DBDIS', [(1.5, 0), (5.75, 1)], drive='m', label='DBDIS', lanes=1)
    f.bus('D', [(0, 'z'), (2.25, 'v'), (6.85, 'z'), (15.75, 'v')], drive='m', label='DATA', lanes=1)
    f.level('PBR', [(PBR_ON, 0), (PBR_OFF, 1)], label='PBR', lanes=1)
    f.level('PBG', [(PBG_ON, 0), (PBG_OFF, 1), (PBG_NEXT, 0)], drive='m', label='PBG', lanes=1)
    f.level('PBGACK', [(ACK_ON, 0), (ACK_OFF, 1)], label='PBGACK', lanes=0)

    f.span('CLK', 0, 6.05, 6.95, '7', 'in')
    f.span('LAS', 0, 5.6, 7.65, '122', 'in')
    f.span('DBDIS', 0, 11.0, PBG_OFF, '34', 'outL')
    f.span('DBDIS', 0, ACK_OFF, BACK, '43', 'outL')
    f.span('D', 0, PBR_ON, 3.05, '47A', 'outL')
    f.span('D', 0, 7.0, PBG_ON, '33', 'outL')
    f.span('D', 0, PBR_OFF, PBG_OFF, '36', 'in')
    f.twin('PBR', 0, PBR_ON, PBG_ON, '35A', '35B', 'in')
    f.span('PBR', 0, PBG_ON, PBG_OFF, '39A', 'in')
    f.span('PBR', 0, PBG_OFF, PBG_NEXT, '39', 'in')
    f.span('PBG', 0, ACK_ON, PBG_OFF, '37', 'in')
    return f


# ------------- 12-9. CPU space read from MC68851 or other coprocessor ----
# The tables cite 41B for this figure; the figure draws 40B instead, which
# they cite for Figure 12-4 only (see the figure page).
def fig9():
    f = F("Figure 12-9. CPU Space Read From MC68851 or From Other Coprocessor "
          "(CLI Asserted by MC68851) Timing Diagram", states=14,
          labels=['S0', '', 'S2', '', 'Sw', '', 'Sw', '', 'S4', '', 'S0', '', '', ''],
          lead=0.2, trail=-0.1)
    AV, AX = 0.47, 10.45
    LAS_ON, LAS_OFF, LAS_NEXT = 1.72, 9.6, 11.5
    DB_ON, DB_OFF = 5.65, 11.6
    DV, DX = 6.5, 10.8
    DSK1, DSK2, DSK_OFF, DSK_Z = 6.55, 7.0, 10.08, 10.2
    PV, PX, CLI_ON, CLI_OFF = 2.1, 12.05, 3.95, 11.75
    f.clock('CLK', label='CLOCK', lanes=0)
    f.bus('LA', [(0, 'v'), (0.27, 'v'), (AX, 'v')], drive='p',
          label='LA8-LA31, A0-A7,|SIZ0/SIZ1', lanes=0)
    f.level('FC', [(0.5, 1), (10.33, 0)], start=0, drive='p', label='FC0-FC2|(FC3=0)', lanes=0)
    f.level('RW', [(0.5, 1), (AX, 0)], start=0, drive='p', label='R/W', lanes=1)
    f.level('LAS', [(LAS_ON, 0), (LAS_OFF, 1), (LAS_NEXT, 0)], drive='p', label='LAS', lanes=1)
    f.level('DS', [(LAS_ON, 0), (LAS_OFF, 1), (LAS_NEXT, 0)], drive='p', label='DS', lanes=1)
    f.level('DBDIS', [(DB_ON, 1), (DB_OFF, 0)], start=0, drive='m', label='DBDIS', lanes=2)
    f.bus('D', [(0, 'v'), (1.85, 'z'), (DV, 'v'), (DX, 'v')], label='DATA', lanes=1)
    f.window('D', DV, DX)
    f.level('DSK1', [(DSK1, 0), (DSK_OFF, 1)], label='DSACKx', lanes=2)
    f.pulse('DSK1', DSK1, DSK_OFF)
    f.level('DSK2', [(DSK2, 0), (DSK_OFF, 1)], label='DSACKx', lanes=1)
    f.pulse('DSK2', DSK2, DSK_OFF)
    f.bus('PA', [(0, 'v'), (PV, 'v'), (PX, 'v')], drive='m', label='PA8-PA31', lanes=1)
    f.level('CLI', [(CLI_ON, 0), (CLI_OFF, 1)], drive='m', label='CLI', lanes=0)

    f.twin('RW', 0, LAS_ON, 6.0, '112A', '112B', 'in')
    f.discs('RW', 0, LAS_OFF, AX, ['93A', '93B', '97'], 'outL')
    f.discs('LAS', 0, AV, LAS_ON, ['92A', '92B', '96'], 'outR')
    f.span('LAS', 0, 6.0, 6.6, '23', 'outR')
    f.span('DS', 0, 5.05, DB_ON, '41A', 'outL')
    f.span('DS', 0, 11.0, DB_OFF, '40B', 'outR')
    f.span('DBDIS', 0, LAS_OFF, DX, '53A', 'in')
    f.span('DBDIS', 1, DB_ON, DV, '56', 'outR')
    f.span('DBDIS', 1, DX, DB_OFF, '56A', 'outR')
    f.span('D', 0, 3.0, CLI_ON, '116A', 'in')
    f.span('D', 0, 6.0, DSK1, '111', 'outR')
    f.span('D', 0, LAS_OFF, DX, '25', 'in')
    f.twin('DSK1', 0, LAS_ON, CLI_ON, '124A', '124B', 'in')
    f.span('DSK1', 0, DSK1, DSK2, '110', 'outL')
    f.span('DSK1', 0, LAS_OFF, DSK_Z, '114', 'outR')
    f.span('DSK1', 1, LAS_OFF, DSK_OFF, '113', 'outL')
    f.span('DSK2', 0, AV, PV, '95', 'in')
    f.span('DSK2', 0, PV, CLI_ON, '123', 'in')
    f.span('DSK2', 0, CLI_OFF, PX, '127', 'outL')
    f.span('PA', 0, LAS_OFF, CLI_OFF, '126', 'in')
    return f


# --------------- 12-10. CPU space write to MC68851 or other coprocessor ----
# A "time passes" break between the second and third wait states.
def fig10():
    f = F("Figure 12-10. CPU Space Write To MC68851 or To Other Coprocessor "
          "(CLI Asserted by MC68851) Timing Diagram", states=16,
          labels=['S0', '', 'S2', '', 'Sw', '', 'Sw', '', 'Sw', '', 'S4', '', 'S0', '', '', ''],
          lead=0.2, trail=-0.15)
    AV, AX = 0.47, 12.35
    LAS_ON, DS_ON, NEG, NEXT = 1.75, 3.85, 11.55, 13.5
    DV, DX, DZ = 2.95, 12.8, 12.9
    DSK1, DSK2, DSK_OFF = 8.98, 9.25, 12.1
    PV, PX, CLI_ON, CLI_OFF = 1.98, 14.1, 3.88, 13.8
    f.clock('CLK', label='CLOCK', lanes=0)
    f.bus('LA', [(0, 'v'), (0.3, 'v'), (12.4, 'v')], drive='p',
          label='LA8-LA31, A0-A7,|SIZ0/SIZ1', lanes=0)
    f.level('FC', [(0.52, 1), (12.3, 0)], start=0, drive='p', label='FC0-FC2|(FC3=0)', lanes=0)
    f.level('RW', [(0.52, 0), (AX, 1)], drive='p', label='R/W', lanes=1)
    f.level('LAS', [(LAS_ON, 0), (NEG, 1), (NEXT, 0)], drive='p', label='LAS', lanes=1)
    f.level('DS', [(DS_ON, 0), (NEG, 1), (NEXT, 0)], drive='p', label='DS', lanes=0)
    f.level('DBDIS', [], start=0, drive='m', label='DBDIS', lanes=1)
    f.bus('D', [(0, 'v'), (1.85, 'z'), (DV, 'v'), (DX, 'z'), (13.5, 'v')], label='DATA', lanes=1)
    f.window('D', DV, DX, 'p')
    f.level('DSK1', [(DSK1, 0), (DSK_OFF, 1)], label='DSACKx', lanes=1)
    f.pulse('DSK1', DSK1, DSK_OFF)
    f.level('DSK2', [(DSK2, 0), (DSK_OFF, 1)], label='DSACKx', lanes=1)
    f.pulse('DSK2', DSK2, DSK_OFF)
    f.bus('PA', [(0, 'v'), (PV, 'v'), (PX, 'v')], drive='m', label='PA8-PA31', lanes=1)
    f.level('CLI', [(CLI_ON, 0), (CLI_OFF, 1)], drive='m', label='CLI', lanes=0)
    f.brk(7.4)

    f.discs('RW', 0, AV, LAS_ON, ['92A', '92B', '96'], 'outR')
    f.span('RW', 0, 8.0, DSK1, '111', 'in')
    f.discs('RW', 0, NEG, AX, ['93A', '93B', '97'], 'outR')
    f.twin('LAS', 0, LAS_ON, DSK1, '112A', '112B', 'in')
    f.span('DBDIS', 0, DV, DS_ON, '108', 'in')
    f.span('DBDIS', 0, NEG, DX, '109A', 'in')
    f.span('D', 0, NEG, DZ, '109B', 'in')
    f.twin('DSK1', 0, LAS_ON, CLI_ON, '124A', '124B', 'in')
    f.span('DSK1', 0, DSK1, DSK2, '110', 'outL')
    f.span('DSK1', 0, NEG, DSK_OFF, '113', 'outL')
    f.span('DSK2', 0, AV, PV, '95', 'in')
    f.span('DSK2', 0, PV, CLI_ON, '123', 'in')
    f.span('DSK2', 0, CLI_OFF, PX, '127', 'outL')
    f.span('PA', 0, NEG, CLI_OFF, '126', 'in')
    return f


# ----------------------------- 12-11. reset and mode select timing -------
# Drawn in another style from the other foldouts: a square-wave clock, rows
# in an unknown state hatched, and no key, so its line weights are copied
# as printed but say nothing about who drives what. The unit of time here
# is one clock cycle, not one bus state. A "time passes" break stands for
# the rest of the reset period.
def fig11():
    f = F("Figure 12-11. Reset and Mode Select Timing Diagram", states=17,
          labels=[''] * 17, lead=0.6, trail=-0.37, key=False, grid=False)
    RST_ON, RST_OFF = 0.76, 12.0
    f.square('CLK', 'CLOCK', lanes=0)
    f.level('VCC', [(-0.33, 1)], start=0, drive='m', label='VCC (+5 V)', lanes=1)
    f.level('RESET', [(RST_ON, 0), (RST_OFF, 1)], label='RESET', lanes=1)
    f.blank('DBDIS', 'DBDIS', lanes=1)
    f.hatch('DBDIS', -0.6, 8.85, 'x')
    f.tail('DBDIS', 8.95, [(0, 1)])
    f.blank('D', 'DATA BUS', lanes=1)
    f.hatch('D', -0.6, 9.4, '/', 'x')
    f.window('D', 9.4, 12.82, 'x')
    f.window('D', 12.82, None, 'x')
    f.blank('BUS', 'BUS CONTROL', lanes=1)
    f.hatch('BUS', -0.6, 4.87, 'x')
    f.parts.append('<line class="w wx" x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f"/>' % (
        f.x(4.87) + SLOPE / 2, f.rows['BUS']['top'] + AMP / 2, f.x(16.63),
        f.rows['BUS']['top'] + AMP / 2))
    f.blank('LAS', 'LAS', lanes=0)
    f.hatch('LAS', -0.6, 8.85, 'x')
    f.tail('LAS', 8.95, [(0, 1), (15.9, 0)])
    f.brk(7.87)

    f.twin('VCC', 0, RST_ON, RST_OFF, '79', '79A', 'in')
    f.span('VCC', 0, 11.88, 12.15, '32', 'outR')
    f.span('DBDIS', 0, 9.4, RST_OFF, '83', 'in')
    f.span('DBDIS', 0, RST_OFF, 12.82, '82', 'outR')
    f.span('D', 0, RST_ON, 4.87, '80', 'in')
    f.span('BUS', 0, RST_OFF, 15.9, '81', 'in')
    return f


FIGURES = {
    2: ('figure-12-02-clock-input-timing.svg', fig2),
    3: ('figure-12-03-mc68851-initiated-read-cycle.svg', fig3),
    4: ('figure-12-04-mc68851-initiated-write-cycle.svg', fig4),
    5: ('figure-12-05-synchronous-mode-translation.svg', fig5),
    6: ('figure-12-06-logical-master-relinquish-and-retry.svg', fig6),
    7: ('figure-12-07-logical-bus-arbitration-by-asynchronous-master.svg', fig7),
    8: ('figure-12-08-physical-bus-arbitration.svg', fig8),
    9: ('figure-12-09-cpu-space-read.svg', fig9),
    10: ('figure-12-10-cpu-space-write.svg', fig10),
    11: ('figure-12-11-reset-and-mode-select.svg', fig11),
}


def main(which):
    for key in sorted(which or FIGURES):
        name, build = FIGURES[key]
        path = os.path.join(HERE, name)
        build().write(path)
        print('%-56s %d bytes' % (name + ':', os.path.getsize(path)))


if __name__ == '__main__':
    main([int(a) for a in sys.argv[1:]])
