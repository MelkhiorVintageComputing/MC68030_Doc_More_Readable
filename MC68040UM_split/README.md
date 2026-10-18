# M68040 User's Manual — split by section

`MC68040UM.pdf` is Motorola's M68040 user's manual (M68040UM/AD, © 1990, revised 1992
and 1993, reprinted by Freescale), 442 pages covering five parts: the MC68040, the
MC68LC040 (no floating-point unit), the MC68EC040 (no floating-point unit and no MMU), and
the 3.3 V MC68040V and MC68EC040V. Like the MC68020 manual it has a real text layer and an
outline of its own.

This directory holds the same 442 pages cut into 22 PDFs, with the outline carried through
and every figure and table caption added; the electrical specifications of all four
device sections as CSV, checked against an independent reading; the six AC timing figures
redrawn as SVG, each with a page carrying every part's limits beside it; and the worked
thermal examples of §11.9, with their arithmetic redone.

The source PDF is **not** in this repository. See the [root README](../README.md) for how
to identify the right file.

## The parts

| File | PDF pages | Printed | Pages | Bookmarks |
|---|--:|---|--:|--:|
| [`00-front-matter.pdf`](00-front-matter.pdf) | 1–3 | cover, title, preface (iv) | 3 | 1 |
| [`01-table-of-contents.pdf`](01-table-of-contents.pdf) | 4–14 | vi…xvi | 11 | 1 |
| [`02-list-of-illustrations.pdf`](02-list-of-illustrations.pdf) | 15–19 | xvii…xxi | 5 | 1 |
| [`03-list-of-tables.pdf`](03-list-of-tables.pdf) | 20–21 | xxii…xxiii | 2 | 1 |
| [`04-section-01-introduction.pdf`](04-section-01-introduction.pdf) | 22–41 | 1-1…1-20 | 20 | 19 |
| [`05-section-02-integer-unit.pdf`](05-section-02-integer-unit.pdf) | 42–49 | 2-1…2-8 | 8 | 10 |
| [`06-section-03-memory-management-unit.pdf`](06-section-03-memory-management-unit.pdf) | 50–84 | 3-1…3-35 | 35 | 49 |
| [`07-section-04-instruction-and-data-caches.pdf`](07-section-04-instruction-and-data-caches.pdf) | 85–102 | 4-1…4-18 | 18 | 29 |
| [`08-section-05-signal-description.pdf`](08-section-05-signal-description.pdf) | 103–119 | 5-1…5-17 | 17 | 57 |
| [`09-section-06-jtag-test-access-port.pdf`](09-section-06-jtag-test-access-port.pdf) | 120–142 | 6-1…6-23 | 23 | 29 |
| [`10-section-07-bus-operation.pdf`](10-section-07-bus-operation.pdf) | 143–213 | 7-1…7-71 | 71 | 85 |
| [`11-section-08-exception-processing.pdf`](11-section-08-exception-processing.pdf) | 214–244 | 8-1…8-31 | 31 | 35 |
| [`12-section-09-floating-point-unit.pdf`](12-section-09-floating-point-unit.pdf) | 245–291 | 9-1…9-47 | 47 | 53 |
| [`13-section-10-instruction-timings.pdf`](13-section-10-instruction-timings.pdf) | 292–328 | 10-1…10-37 | 37 | 18 |
| [`14-section-11-electrical-and-thermal-characteristics.pdf`](14-section-11-electrical-and-thermal-characteristics.pdf) | 329–350 | 11-1…11-22 | 22 | 33 |
| [`15-section-12-ordering-information-and-mechanical-data.pdf`](15-section-12-ordering-information-and-mechanical-data.pdf) | 351–360 | 12-1…12-10 | 10 | 13 |
| [`16-appendix-a-mc68lc040.pdf`](16-appendix-a-mc68lc040.pdf) | 361–376 | A-1…A-16 | 16 | 26 |
| [`17-appendix-b-mc68ec040.pdf`](17-appendix-b-mc68ec040.pdf) | 377–396 | B-1…B-20 | 20 | 32 |
| [`18-appendix-c-mc68040v-and-mc68ec040v.pdf`](18-appendix-c-mc68040v-and-mc68ec040v.pdf) | 397–427 | C-1…C-31 | 31 | 51 |
| [`19-appendix-d-m68000-family-summary.pdf`](19-appendix-d-m68000-family-summary.pdf) | 428–431 | D-1…D-4 | 4 | 1 |
| [`20-appendix-e-floating-point-emulation.pdf`](20-appendix-e-floating-point-emulation.pdf) | 432–435 | E-1…E-4 | 4 | 5 |
| [`21-index.pdf`](21-index.pdf) | 436–442 | INDEX-1…INDEX-7 | 7 | 21 |

442 pages in, 442 pages out, 570 bookmarks where the source has 333. Conservation is
proved rather than counted: the concatenated text of the 22 parts is byte-for-byte the
text of the whole manual.

The 333 source bookmarks are carried through, each verified by finding its paragraph
number at the head of a line on the page it claims. The 237 added are the figure and table
captions — 173 figures, 64 tables — with titles from the front-matter lists and pages from
the body, a body line being accepted only when it carries the right number and opens the
right title (prose cites figures by number too).

## The electrical specifications

| File | Rows | What is in it |
|---|--:|---|
| [`ac-electrical-specifications.csv`](ac-electrical-specifications.csv) | 852 | clock, output and input AC timing, all four device sections |
| [`ac-table-notes.csv`](ac-table-notes.csv) | 14 | the notes printed under those tables |
| [`dc-electrical-specifications.csv`](dc-electrical-specifications.csv) | 79 | maximum ratings, thermal resistance, DC tables, Appendix C's JTAG DC table |
| [`power-dissipation.csv`](power-dissipation.csv) | 46 | the power dissipation tables |
| [`thermal-examples.csv`](thermal-examples.csv) | 99 | Tables 11-2 to 11-6, the worked thermal examples |

The four device sections — §11 for the MC68040, Appendix A for the MC68LC040, B for the
MC68EC040 and C for the MC68040V/MC68EC040V — specify different speed grades: 25, 33 and
40 MHz; 20, 25, 33 and 40; 20, 25, 33 and 40; and 0–16.67, 25 and 33. Only the MC68040's
output table gives separate limits for its large and small output buffers. So the AC
file is long rather than wide: one row per device, specification, grade and buffer, with
`device`, `table` (`clock`, `output`, `input`), `num`, `footnotes`, `characteristic`,
`grade`, `buffer` (`large`, `small` or empty), `min`, `max` and `unit`, plus the PDF page
and printed folio. Appendix C's tables are headed PRELIMINARY, and several of its cells
are printed `TBD`; they are kept as printed.

`ac-table-notes.csv`'s `applies_to` column says where a note hangs when it is not on a
row: the MC68040's notes 1 and 2 are on its "Large" and "Small" column headings, the
appendices' output-table asterisks are on the table title itself ("see Figures A-5\* to
A-9"), and Appendix C's input-table asterisk is on the signal name MDIS inside two
characteristics.

### How the values were obtained

Parsed, not transcribed — the text layer is real. It mostly decodes correctly, too, with
one exception that matters: the overbar font used for signal names sets the `x` of
`IPLx` with a code point that decodes as "≈". The page shows an x, and it is read as one.

What made the tables hard is their layout. A characteristic too long for one line is
centred vertically on its row, so its first line sits *above* the line carrying the number
and the limits; a footnote marker is set at full size, only raised 3 points; Appendix A
puts its specification numbers on the first line of the characteristic, Appendix C a
little above the middle one, and §11 on the middle one. Reading such a table a line at a
time attaches text to the wrong row. So [`make-spec-csv.py`](make-spec-csv.py) reads it
geometrically: every line that carries limits is a row, each other fragment of text goes
to the row nearest it on the page, and in the number column the lowest token is the
number and anything set above it is a footnote marker.

### How they were checked

[`check-spec-csv.py`](check-spec-csv.py) re-reads every page through poppler — a different
library taking a different route — and requires each row's numbers to turn up there, in
order, on the line that carries the row or within two lines of it:

```
AC: 229 of 229 specifications corroborated by poppler, 0 unexplained
dc-electrical-specifications.csv:    79 of 79 rows corroborated
power-dissipation.csv:               46 of 46 rows corroborated
grade ordering: 0 places where a faster grade has the looser maximum
footnotes: 0 markers used but not defined, 0 notes defined but referenced by no row
   note 4 of MC68040 output names 18, 19, 28, 29; it is marked on 18, 19, 20, 28, 29, 30
named specifications: 1 notes whose markers disagree with their text
thermal arithmetic: 198 results recomputed from their own rows, 8 disagree
```

followed by the eight thermal disagreements, which are listed below. Three of the
MC68040's output notes say which specifications they concern, so the rows carrying each
marker are compared with the numbers its own text gives; and Tables 11-2 to 11-6 are
worked examples of the section's equations, T<sub>C</sub> = T<sub>J</sub> −
P<sub>D</sub>·θ<sub>JC</sub> and T<sub>A</sub> = T<sub>J</sub> − P<sub>D</sub>·θ<sub>JA</sub>,
so every printed result is recomputed from its own row. In the tables with airflow or a
heat sink, the airflow and resistances are printed once per block of rows; a block is one
run of speed grades, and its shared values are spread over all of its rows before the
arithmetic is done.

## The redrawn figures

| Figure | Drawn as | |
|---|---|---|
| [Figure 11-1](figure-11-01-clock-input-timing.md) | 11-1, A-4, B-7, C-12 | Clock Input Timing Diagram |
| [Figure 11-2](figure-11-02-drive-levels.md) | 11-2, C-11 | Drive Levels and Test Points — legend and notes as text |
| [Figure 11-3](figure-11-03-read-write-timing.md) | 11-3, A-5, B-8, C-13 | Read/Write Timing |
| [Figure 11-4](figure-11-04-bus-arbitration-timing.md) | 11-4, A-6, B-9, C-14 | Bus Arbitration Timing |
| [Figure 11-5](figure-11-05-snoop-hit-timing.md) | 11-5, A-7, B-10, C-15 | Snoop Hit Timing |
| [Figure 11-6](figure-11-06-snoop-miss-timing.md) | 11-6, A-8, B-11, C-16 | Snoop Miss Timing |
| [Figure 11-7](figure-11-07-other-signal-timing.md) | 11-7, A-9, B-12, C-17 | Other Signal Timing |
| [Figures C-18 to C-21](figure-c-18-to-c-21-lpstop-timing.md) | C-18 to C-21 | LPSTOP timing — specifications only |

The manual draws each timing figure once per device section, with the same signals and the
same callouts, so one drawing serves all four parts; each page carries every part's
limits beside it, one sub-table per source table. Which rows a figure marks is listed by
hand, because the figures number some callouts by stem — "41" is BG's setup time (41b) on
Figure 11-4, BB's (41a) on 11-5, CDIS/MDIS's and IPLx's (41c, 41d) on 11-7.

Figures 11-3 to 11-7 are generated by [`make-figure-svg.py`](make-figure-svg.py) on
[`timingsvg.py`](timingsvg.py), the drawing engine shared with the other four directories.
Everything in them is timed from BCLK. Each page was rendered at 300 dpi and BCLK's rising
edges located by scanning its rails — they fall on an exact grid — and the two-level
signals measured against that grid; the buses, crossed by callout leaders, were read by
eye against it. Figure 11-1, with two clocks at different rates measured against voltage
thresholds, is drawn by hand. Each page notes what its drawing simplifies.

The engine gained one thing for these figures: a level signal may now start undriven
(`start=None`), as a snooped cycle's TA OUT does. The change is additive; every SVG in the
other four directories regenerates byte-for-byte unchanged, and all five copies of the
engine are identical.

Figure 11-2 defines measurement conventions rather than carrying specifications, so its
page reproduces its legend and notes. Appendix C's four LPSTOP figures are **not redrawn**:
they break single rows with "time passes" marks, write bus values inside the waveforms and
annotate spans in clocks, none of which the engine can show without misrepresenting them.
Their page tabulates the specifications they mark, including the six that exist only for
those parts and are numbered with letters — W, A, B, D, V and Z.

## Where the source contradicts itself

Nothing below is corrected in the split or the CSVs.

### Specifications

* **The input leakage and Hi-Z leakage limits have lost their minus signs.** §11,
  Appendix A and Appendix B all print I<sub>in</sub> and I<sub>TSI</sub> as minimum **20**,
  maximum 20 — a range from +20 to +20, which is not a range. Leakage runs both ways; the
  MC68020 manual's equivalent rows in this repository read −20 to 20.
* **The MC68EC040's leakage limits are in milliamps.** Appendix B prints those same two
  rows as 20 **mA**, where §11 and Appendix A give 20 µA for the same pins — a thousandfold
  difference. The page was checked: the unit is set in Helvetica as "mA", not in Symbol as
  µA.
* **Output note 4 names the wrong specifications.** It says timing specifications 18 and
  19 apply to the data bus in normal operation and that "Specifications 28 and 29 should be
  used when the multiplexed bus mode of operation is enabled". It is marked on 18, 19, 20,
  28, 29 and 30. Specification 28 is *multiplexed address* high impedance, and 30 — marked
  with note 4 but not named by it — is *multiplexed data* valid. "29 and 30" fits; "28 and
  29" does not.
* **Appendices A and B print `IPLÅ`** — an A with a ring — for the interrupt level signals
  `IPLx`, six times. §11 and Appendix C print the x.

### The thermal examples (Tables 11-2 to 11-6)

Each row computes T<sub>C</sub> and T<sub>A</sub> from that row's own P<sub>D</sub>,
T<sub>J</sub> and resistances. Eight printed results do not:

| Table | Row | Printed | Computes to |
|---|---|--:|--:|
| 11-3 | 25 MHz, 100 LFM, 6.3 W — T<sub>A</sub> | 29.90 °C | 29.99 °C |
| 11-3 | 25 MHz, 100 LFM, 8.6 W — T<sub>C</sub> | 84.9 °C | 84.2 °C |
| 11-3 | 33 MHz, 100 LFM, 10.0 W — T<sub>A</sub> | 00.00 °C | −17.00 °C |
| 11-3 | 33 MHz, 1000 LFM, 8.0 W — T<sub>C</sub> | 80.0 °C | 86.0 °C |
| 11-3 | 33 MHz, 1000 LFM, 8.0 W — T<sub>A</sub> | 17.00 °C | 35.60 °C |
| 11-3 | 33 MHz, 1000 LFM, 10.0 W — T<sub>C</sub> | 81.8 °C | 80.0 °C |
| 11-3 | 33 MHz, 1000 LFM, 10.0 W — T<sub>A</sub> | 22.58 °C | 17.00 °C |
| 11-4 | 33 MHz, 100 LFM, 6.3 W — T<sub>A</sub> | 29.9 °C | 29.99 °C |

The 1000 LFM block of Table 11-3 is scrambled rather than mistyped. Its 8.0 W row prints
the 10 W row's results, 80.0 and 17.00; and its 10.0 W row prints 81.8 and 22.58, which are
exactly the results for a dissipation of 9.4 W — a row the table does not have. The
"00.00" for a 10 W part at 100 LFM looks like a negative ambient written as zero, where
Table 11-2 prints its negative ambients as they are (−33.64, −118.00).

### Outline, captions and pages

* **The source outline has a 334th entry, `040UM.pdf`, pointing at page 0** — a file name
  left behind by whoever built it. It is dropped.
* **The outline numbers 5.5.2 Memory Inhibit as "5.5.4".** The page and the table of
  contents both say 5.5.2; the bookmark points at the right page and is kept as printed.
* **Appendix A's output table is headed "A.6.6 A.6.7"** — two paragraph numbers on one
  heading — and the outline carries both, one of them spelled "Specifictions".
* **The outline has no B.7.1.** It repeats "B.7 MC68EC040 Electrical Characteristics" one
  level down where B.7.1 Maximum Ratings belongs.
* **Table 10-1 is captioned "Table 10.1."** — a full stop where every other caption has a
  hyphen.
* **The list of tables calls Table E-2 "MC68040FPSP Floating-Point Instructions"**; the
  body caption, the rest of the manual and the programmer's reference manual call the
  package M68040FPSP. The bookmark takes the body's title.
* **Appendix C's output table is headed "PRELIMIINARY"**; its other tables say
  PRELIMINARY. §11's output table heads its fastest grade "40 Mhz".

### Provenance

The appendix A and B pages carry revision stamps — "MC68LC040 REV2.3 (01/29/2000)" and
"MC68EC040 REV2.3 (01/31/2000)" — in a file whose PDF creation date is June 1995. Those
pages were revised in 2000 and the file rebuilt afterwards; its modification date is 2004.

## Reproducing everything

```sh
python3 split-mc68040um.py      # the 22 part PDFs and their outlines
python3 make-spec-csv.py        # the five CSVs
python3 check-spec-csv.py       # re-reads the PDF and checks them
python3 make-figure-svg.py      # Figures 11-3 to 11-7
python3 make-figure-pages.py    # the figure pages
```

`split-mc68040um.py` needs `pdftk` and `pdftotext`; the others need `mutool` and
`pdftotext`. All of them read `../MC68040UM.pdf`, which is not in this repository.
