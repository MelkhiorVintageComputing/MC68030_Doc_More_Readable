# M68060 User's Manual — split by section

`MC68060UM.pdf` is Motorola's *M68060 User's Manual, including the MC68060, MC68LC060 and
MC68EC060* (M68060UM/AD, © 1994, with an NXP logo added to every page), 416 pages
covering three parts: the MC68060, the MC68LC060 (no floating-point unit) and the MC68EC060 (no floating-point
unit and no MMU). Like the MC68020 and MC68040 manuals it has a real text layer and an
outline of its own. Its Section 12, *Electrical and Thermal Characteristics*, is a later
replacement for the original, stamped PRELIMINARY, which adds the 75 MHz grade and the
TBGA package.

This directory holds the same 416 pages cut into 23 PDFs, with the outline carried through
and every figure and table caption added; the electrical specifications of Section 12 as
CSV, **with Motorola's errata applied**, checked against an independent reading; the
eight timing figures redrawn as SVG, each with a page carrying its limits; the pin
assignments of all four packages the parts were sold in, two of them from documents
outside the manual; and the published errata and the addendum, attached to the parts as
comments and [listed by section](#published-errata-and-addendum).

The source PDFs are **not** in this repository. See the [root README](../README.md) for
how to identify the right files.

## The parts

| File | PDF pages | Printed | Pages | Bookmarks |
|---|--:|---|--:|--:|
| [`00-front-matter.pdf`](00-front-matter.pdf) | 1–3 | cover, title, iii–iv | 3 | 1 |
| [`01-preface.pdf`](01-preface.pdf) | 4 | v | 1 | 1 |
| [`02-acronym-list.pdf`](02-acronym-list.pdf) | 5–6 | vii…viii | 2 | 1 |
| [`03-table-of-contents.pdf`](03-table-of-contents.pdf) | 7–16 | ix…xviii | 10 | 1 |
| [`04-list-of-illustrations.pdf`](04-list-of-illustrations.pdf) | 17–20 | xix…xxii | 4 | 1 |
| [`05-list-of-tables.pdf`](05-list-of-tables.pdf) | 21–24 | xxiii…xxvi | 4 | 1 |
| [`06-section-01-introduction.pdf`](06-section-01-introduction.pdf) | 25–46 | 1-1…1-22 | 22 | 21 |
| [`07-section-02-signal-description.pdf`](07-section-02-signal-description.pdf) | 47–64 | 2-1…2-18 | 18 | 65 |
| [`08-section-03-integer-unit.pdf`](08-section-03-integer-unit.pdf) | 65–69 | 3-1…3-5 | 5 | 10 |
| [`09-section-04-memory-management-unit.pdf`](09-section-04-memory-management-unit.pdf) | 70–99 | 4-1…4-30 | 30 | 45 |
| [`10-section-05-caches.pdf`](10-section-05-caches.pdf) | 100–118 | 5-1…5-19 | 19 | 34 |
| [`11-section-06-floating-point-unit.pdf`](11-section-06-floating-point-unit.pdf) | 119–155 | 6-1…6-37 | 37 | 53 |
| [`12-section-07-bus-operation.pdf`](12-section-07-bus-operation.pdf) | 156–232 | 7-1…7-77 | 77 | 95 |
| [`13-section-08-exception-processing.pdf`](13-section-08-exception-processing.pdf) | 233–261 | 8-1…8-29 | 29 | 31 |
| [`14-section-09-jtag-and-debug-pipe-control-modes.pdf`](14-section-09-jtag-and-debug-pipe-control-modes.pdf) | 262–296 | 9-1…9-35 | 35 | 31 |
| [`15-section-10-instruction-execution-timing.pdf`](15-section-10-instruction-execution-timing.pdf) | 297–322 | 10-1…10-26 | 26 | 53 |
| [`16-section-11-applications-information.pdf`](16-section-11-applications-information.pdf) | 323–342 | 11-1…11-20 | 20 | 33 |
| [`17-section-12-electrical-and-thermal-characteristics.pdf`](17-section-12-electrical-and-thermal-characteristics.pdf) | 343–354 | 12-1…12-12 | 12 | 16 |
| [`18-section-13-ordering-information-and-mechanical-data.pdf`](18-section-13-ordering-information-and-mechanical-data.pdf) | 355–359 | 13-1…13-5 | 5 | 8 |
| [`19-appendix-a-mc68lc060.pdf`](19-appendix-a-mc68lc060.pdf) | 360 | A-1 | 1 | 1 |
| [`20-appendix-b-mc68ec060.pdf`](20-appendix-b-mc68ec060.pdf) | 361 | B-1 | 1 | 3 |
| [`21-appendix-c-mc68060-software-package.pdf`](21-appendix-c-mc68060-software-package.pdf) | 362–390 | C-1…C-29 | 29 | 38 |
| [`22-appendix-d-mc68060-instructions.pdf`](22-appendix-d-mc68060-instructions.pdf) | 391–416 | D-1…D-26 | 26 | 4 |

416 pages in, 416 pages out, 547 bookmarks where the source has 303. Conservation is
proved rather than counted: the concatenated text of the 23 parts is byte-for-byte the
text of the whole manual. The manual has no index.

The 303 source bookmarks are carried through, each verified by finding its paragraph
number at the head of a line on the page it claims; all 303 are found. Its 21 top-level
entries become the roots of their parts, keeping the outline's own spellings, inconsistent
as they are ("Sec. 1- Introduction", "Sec. 2 - Signal Description", "Appx. B-MC68EC060") —
but for one: the outline spells Appendix D "Insturctions", and its root is spelled
correctly. The outline has no entry for Appendix A, nor for the front matter; those two
roots are added. The other 242 added are the figure and table captions — 151 figures, 91
tables — with titles from the front-matter lists and pages from the body, a body line
being accepted only when it carries the right number and opens the right title (prose
cites figures by number too).

The source file carries an owner password that permits printing and copying; the parts
do not.

## The electrical specifications

| File | Rows | What is in it |
|---|--:|---|
| [`ac-electrical-specifications.csv`](ac-electrical-specifications.csv) | 265 | clock, output and input AC timing |
| [`ac-table-notes.csv`](ac-table-notes.csv) | 13 | the notes printed under those tables, and the power table's |
| [`dc-electrical-specifications.csv`](dc-electrical-specifications.csv) | 19 | maximum ratings, thermal resistance, DC characteristics |
| [`power-dissipation.csv`](power-dissipation.csv) | 24 | the power dissipation table |
| [`errata-corrections.csv`](errata-corrections.csv) | 54 | every numeric correction of the errata sheet, and what was done with it |

Section 12 specifies the three parts together, at 50, 66 and 75 MHz. Its output table
gives two columns per grade, "Pad Starts at 5.5 V" and "Pad Starts at V<sub>CC</sub>" —
the first for a three-state pin that a 5 V device may have left at 5.5 V — so the AC file
is long rather than wide: one row per specification, grade and pad column, with `table`
(`clock`, `output`, `input`), `num`, `footnotes`, `characteristic`, `grade`, `pad`,
`condition`, `unit`, and the PDF page and printed folio.

### The errata are applied

Each AC row carries **two pairs of limits**: `printed_min` and `printed_max`, as the page
prints them, and `min` and `max`, the limits to design to once the errata sheet is
applied; `errata` and `errata_scope` name the item and the mask sets it covers. The power
file does the same with `printed_value` and `value`. Every numeric correction is a row of
`errata-corrections.csv`, with one of these outcomes:

* **applied** — the manual prints the old value and the erratum's is used: P4 (45a), P9
  (52), P12 (21, 38), P13 (42d), S6 (44a), S12 (18) and S14 (LPSTOP with CLK stopped,
  30 mW → 175 mW);
* **already printed** — this edition prints the erratum's value: S4 (55), S6 (15, 41d,
  51) and S13 (17). Section 12 was replaced after the sheet was written;
* **superseded** — S5 gives 2.5 ns for the output holds 12, 19, 58, 60 and 62; this
  edition prints 2 ns. An output hold is what the processor guarantees, so the lower
  minimum is the one a design can rely on, and the printed value is kept;
* **added** — S11 adds a condition rather than changing a limit: 41d and 51 need 3 ns when
  leaving LPSTOP. Those are extra rows, `condition` = `leaving LPSTOP`, with no printed
  value.

The P items apply to mask sets 1F43G and 1G65V only — `errata_scope` says so — and the S
items, "Spec Changes", to every mask set. The errata sheet is dated October 1996 and speaks
of 50 and 66 MHz parts; the 75 MHz columns are later than it and are left as printed.
Two corrections concern prose rather than tables and are listed in the CSV with
`table` = `text`: S3, the thermal resistor's temperature coefficient and resistance (page
2-17), and H5, the length of RSTI assertion at power-on (pages 7-71 and 7-73).

### How the values were obtained and checked

Parsed, not transcribed, by [`make-spec-csv.py`](make-spec-csv.py): every line that
carries limits is a row, each other fragment of text goes to the row nearest it on the
page — a long characteristic is centred on its row — and a superscript in the number
column is a footnote marker. The text layer decodes Section 12's MacRoman punctuation and
its Symbol-font θ and µ as other characters; they are put back.

[`check-spec-csv.py`](check-spec-csv.py) re-reads the tracked part through poppler — a
different library taking a different route — so it runs on a fresh clone:

```
A. 67 AC rows read again and matched
B. 22 static rows and power modes read again and matched
C. limits monotonic across grades; printed exceptions: input 44a  min: [2.0, 1.0, 2.0]
D. 23 changed limits, each accounted for by a listed correction
E. 54 corrections found in the words of their errata
0 unexplained mismatches
```

C requires that no limit loosen as the clock gets faster; the one place the printed
table does, 44a at 66 MHz, is the one erratum S6 corrects. D requires every limit that
differs from the printed one to be a listed correction, and E — run when the errata sheet
is present — that each correction's value, specification number and grade appear in the
erratum's own words.

## The pin assignments

[`pin-assignments.md`](pin-assignments.md) puts the four packages side by side, one row
per signal and one column per package, and marks the active-low signals:

| Column | Package | Source | Status |
|---|---|---|---|
| `pga` | 223-location PGA, 206 pins | §13.2.1 | offered |
| `cqfp208` | 208-pin CQFP | §13.2.2 | withdrawn by the addendum and erratum G4 |
| `cqfp240` | 240-pin CQFP, MC68LC060 and MC68EC060 only | `MC68060PP2.pdf` | replaces the 208-pin (G4) |
| `tbga304` | 304-ball TBGA, MC68LC060 and MC68EC060 only | `MC68060ZUPOD.pdf`, case outline `MC68060CO.pdf` | marked "Motorola Confidential" |

The data is in [`pin-assignments.csv`](pin-assignments.csv) and
[`pin-assignment-packages.csv`](pin-assignment-packages.csv). The drawings are read from
the text layer and the vector paths, not by eye, and checked against §9's boundary-scan
pin map, which agrees on all 206 grid-array pins and lists exactly its 17 blank
locations; against the power-pin tables and the pin counts printed on the manual's two
drawings; the TBGA against its case outline, which gives the ball lettering the
ball-definition sheet leaves out; and all four against each other — every package carries the same 122 signals, and every
pin number printed round a quad flat pack falls on the pin the count gives it. Two
faults turn up: the 208-pin CQFP's power table lists pin 53 twice and omits 45 and 54, and
the TBGA sheet's overbars are wrong on four signals. Details are
[in the document](pin-assignments.md#what-the-drawings-show).

## The redrawn figures

| Figure | |
|---|---|
| [Figure 12-1](figure-12-01-clock-input-timing.md) | Clock Input Timing Diagram |
| [Figure 12-2](figure-12-02-reset-configuration-timing.md) | Reset Configuration Timing |
| [Figure 12-3](figure-12-03-read-write-timing.md) | Read/Write Timing |
| [Figure 12-4](figure-12-04-bus-arbitration-timing.md) | Bus Arbitration Timing |
| [Figure 12-5](figure-12-05-bus-arbitration-timing-continued.md) | Bus Arbitration Timing (Continued) |
| [Figure 12-6](figure-12-06-cla-timing.md) | CLA Timing |
| [Figure 12-7](figure-12-07-snoop-timing.md) | Snoop Timing |
| [Figure 12-8](figure-12-08-other-signals-timing.md) | Other Signals Timing |

Each page carries the redrawn figure and the limits of every specification it marks, **as
corrected by the errata**: a corrected limit is in bold and links to its erratum, and
every erratum touching a row on the page is listed under its table with what the manual
prints. Which rows a figure marks is listed by hand, because Figure 12-3 numbers the
setup time of five signals as one callout, "22", that the table splits into 22a to 22e.

All eight figures are generated by [`make-figure-svg.py`](make-figure-svg.py) on
[`timingsvg.py`](timingsvg.py), the drawing engine shared with the other directories and
identical to their copies. Unlike the earlier manuals' figures, these were not measured
by eye: every edge, crossing and callout tick was read from the page's vector paths and
converted to the grid of the figure's dashed reference lines. The source draws CLK broken
between those edges, since BCLK may run at the full, half or quarter CLK rate; it is drawn
here as a plain clock. Four rows — CLKEN in Figure 12-1, BG in 12-4 and 12-5, CLA in 12-6 —
are drawn with both levels between two sampling windows, and the second level is dashed.
Each page notes what its drawing simplifies.

## Published errata and addendum

Motorola published two documents correcting this manual, neither of them in this
repository:

| File | What it is | Bytes | SHA-256 |
|---|---|--:|---|
| `MC68060DE.pdf` | *68060 ERRATA*, Rev 4.0, 10/18/96: 37 items in eight categories, with the production mask sets each applies to | 87,591 | `8d396ab5ef7757dfeec84b61ed7ad96e92a1339da59949be6bb90257961f046f` |
| `MC68060UMAD.pdf` | *Addendum to MC68060 User Manual*, MC68060UMAD/AD, 25 March 1998: one item, the 208-pin CQFP withdrawn | 194,008 | `7d43c762f49a3ad3b0856e7425432c44ebd199de0ae619d1b3342429ba91b91a` |

Each item is attached to the part PDFs as a comment (a sticky note in the left margin,
beside the heading, caption or line it concerns), carrying the item's text verbatim and,
where there is one, the remark given below — 54 comments in 14 parts. They are listed here
by the section they concern; an item concerning several sections is listed in each, and
then every item is given once, verbatim.

The errata sheet's first page is a table of four production mask sets: 1F43G and 1G65V
(MC68060, MC68LC060 and MC68EC060), 2G59Y (MC68LC060 and MC68EC060) and 0E41J (MC68060).
Of the 22 items before the "Spec Changes", all apply to 1F43G and 1G65V but F6, which
applies to 1F43G alone, and G4, to 2G59Y alone; none applies to 0E41J. The 15 "Spec
Changes", S1a to S14, apply to every mask set and "will NOT be changed in future mask
sets". What the comparison with the
manual found:

* **Several spec changes are already in this edition**, whose Section 12 is later than
  the sheet: S4, S13, and three of S6's four values. S5 is superseded by a lower printed
  value (see [above](#the-errata-are-applied)).
* **The sheet names the wrong page for the THERM resistor.** S3 places the paragraph on
  page 2-16; it is on 2-17.
* **The workaround for I14 and I15 sets a bit the manual calls reserved.** It sets bit 5
  of the Processor Configuration Register, which on mask sets 1F43G and 1G65V disables the
  store/load bypass; page 3-5 marks bits 6–2 reserved, always zero.
* **J3's list of boundary-scan cells counts the other way from Table 9-3.** The BSDL
  description of §9.1.6 numbers its boundary register from the far end: its bit *n* is
  Table 9-3's bit 213 − *n*. That holds for all 214 cells.
* **G4 and the addendum change the package offering**, and the pin assignments follow
  them ([above](#the-pin-assignments)). Page 13-3 of this copy already carries the overlay
  "QFP PACKAGE NOT AVAILABLE / UPDATED 3/25/98".

<!-- make-errata.py: begin -->

### By section of the manual

#### [Sec. 1- Introduction](06-section-01-introduction.pdf)

* **p. 1-15 — Memory indirect modes with word base and long outer displacement.** [I16](#erratum-i16).

* **p. 1-19 — MOVE An,USP at the target of a mispredicted branch.** [I11](#erratum-i11).

* **p. 1-20 — TRAPcc paired with an operand read: the read is not cancelled.** [I13](#erratum-i13).

#### [Sec. 2 - Signal Description](07-section-02-signal-description.pdf)

* **p. 2-10 — SNOOP asserted during reset can corrupt the initial PC fetch.** [S8](#erratum-s8).

* **p. 2-17 — THERM resistor: about 2.8 Ω/°C and 780 Ω at 25 °C.** [S3](#erratum-s3).

  Not corrected in this edition, which still gives 1.2 Ω/°C and 400 Ω. The errata sheet cites page 2-16 of the "rev. 1" manual; here the paragraph is on page 2-17.

#### [Sec. 3- Integer Unit](08-section-03-integer-unit.pdf)

* **p. 3-5 — Store/load bypass: stale or internal data; workaround sets PCR bit 5.** [I14](#erratum-i14), [I15](#erratum-i15).

  This page marks bits 6–2 reserved and says they must always be zero. The errata sheet's workaround for I14 and I15 sets bit 5, which on mask sets 1F43G and 1G65V disables the store/load bypass; the manual does not document the bit.

* **p. 3-5 — EDEBUG and implicit bus ownership: data bus driven one clock too long.** [H6](#erratum-h6).

#### [Sec. 4- Memory Management Unit](09-section-04-memory-management-unit.pdf)

* **p. 4-19 — FBcc pre-instruction exception during an instruction-side table search corrupts a descriptor.** [I12a](#erratum-i12a).

* **p. 4-19 — Operand-pipeline fault during a locked instruction-side table search drives undefined bus values.** [I12b](#erratum-i12b).

#### [Sec. 5- Caches](10-section-05-caches.pdf)

* **p. 5-6 — CPUSHP/CINVP on the instruction cache misses set 0 unless A10–A4 are zero.** [S7](#erratum-s7).

* **p. 5-7 — One physical page mapped both copyback and writethrough.** [S1a](#erratum-s1a), [S1b](#erratum-s1b).

* **p. 5-8 — Cache-mode mismatch in the instruction cache invalidates the wrong line.** [S2](#erratum-s2).

  This section promises that a resident line whose page becomes cache inhibited is invalidated; for the instruction cache, S2 withdraws that.

#### [Sec. 6- Floating-Point Unit](11-section-06-floating-point-unit.pdf)

* **p. 6-27 — FMOVE.P with a dynamic k-factor sets OVFL, AOVFL and AINEX.** [F5](#erratum-f5).

#### [Sec. 7- Bus Operation](12-section-07-bus-operation.pdf)

* **p. 7-4 — Operand-pipeline fault during a locked instruction-side table search drives undefined bus values.** [I12b](#erratum-i12b).

* **p. 7-4 — TRAPcc paired with an operand read: the read is not cancelled.** [I13](#erratum-i13).

* **p. 7-38 — LPSTOP operation is sampled, not 100% production tested.** [G3](#erratum-g3).

* **p. 7-45 — Specs 41d and 51 on leaving LPSTOP: 3 ns.** [S11](#erratum-s11).

* **p. 7-52 — Alternate master asserting BB without TS: the MC68060 may take the bus.** [H4](#erratum-h4).

* **pp. 7-71, 7-73 — RSTI must be asserted for 11 BCLK periods, not 10.** [H5](#erratum-h5).

  *p. 7-71:* Not corrected in this edition: it still says ten BCLK cycles at power-on.

  *p. 7-73:* Not corrected in this edition: it still says ten BCLK periods, and Figure 7-49 still marks "t > 10".

* **p. 7-71 — SNOOP asserted during reset can corrupt the initial PC fetch.** [S8](#erratum-s8).

#### [Sec. 8- Exception Processing](13-section-08-exception-processing.pdf)

* **p. 8-5 — TEA on a discarded cache-inhibited prefetch may be taken.** [S9](#erratum-s9).

* **p. 8-7 — Odd exception vector: the address error vector is fetched from the wrong place.** [E2](#erratum-e2).

* **p. 8-27 — Store/push buffer TEA may be delayed to the next exception.** [S10](#erratum-s10).

#### [Sec. 9- IEEE 1149-1 Test and Debug Pipe Control Modes](14-section-09-jtag-and-debug-pipe-control-modes.pdf)

* **pp. 9-4, 9-13 — EXTEST: the data-bus output cells capture undefined data.** [J3](#erratum-j3).

  *p. 9-13:* The bit list the errata sheet gives - 142, 144, 147 ... 210, 212 - is exactly the 32 O.Pin cells of D31–D0 in this table. The BSDL listing of 9.1.6 numbers the same register from the other end (bit n here is its bit 213 − n), so there these cells are bits 71, 69, 66 ... 3, 1 - the BC\_2 output3 cells of D(31) to D(0).

* **pp. 9-5, 9-11 — Boundary scan in LPSTOP with CLK stopped: the CLK cell reads 0.** [J4](#erratum-j4).

  *p. 9-11:* Bit 73 is the I.Obs cell of CLK in this table; in the BSDL listing of 9.1.6, which numbers the register from the other end, it is bit 140.

* **pp. 9-6, 9-29 — HIGHZ (and debug command $0D) does not three-state the outputs.** [J2](#erratum-j2).

#### [Sec. 10- Instruction Execution Timing](15-section-10-instruction-execution-timing.pdf)

* **pp. 10-1, 10-24 — Five-instruction FP sequence forwards the wrong address register.** [F6](#erratum-f6).

* **p. 10-7 — MOVE An,USP at the target of a mispredicted branch.** [I11](#erratum-i11).

* **p. 10-14 — Memory indirect modes with word base and long outer displacement.** [I16](#erratum-i16).

#### [Sec. 11- Applications Information](16-section-11-applications-information.pdf)

* **p. 11-2 — Store/load bypass: stale or internal data; workaround sets PCR bit 5.** [I14](#erratum-i14), [I15](#erratum-i15).

* **p. 11-2 — EDEBUG and implicit bus ownership: data bus driven one clock too long.** [H6](#erratum-h6).

#### [Sec. 12 - Electrical and Thermal Characteristics](17-section-12-electrical-and-thermal-characteristics.pdf)

* **p. 12-1 — LPSTOP operation is sampled, not 100% production tested.** [G3](#erratum-g3).

* **p. 12-1 — LPSTOP with CLK stopped: up to 175 mW, not 30 mW.** [S14](#erratum-s14).

  Not corrected in this edition, which prints 30 mW in every column that has a value.

* **p. 12-3 — Spec 55, CLKEN setup: 8 ns at 50 MHz, 7 ns at 66 MHz.** [S4](#erratum-s4).

  Already corrected in this edition: 8, 7 and 5.5 ns.

* **pp. 12-4, 12-4 — Specs 21 and 38 at 50 MHz: 18 ns, not 12.** [P12](#erratum-p12).

  *p. 12-4:* Not corrected in this edition, which prints 12 ns at 50 MHz. Mask sets 1F43G and 1G65V only.

  *p. 12-4:* Not corrected in this edition, which prints 12 ns at 50 MHz. Mask sets 1F43G and 1G65V only.

* **p. 12-4 — Output hold specs 12, 19, 58, 60, 62: 2.5 ns, not 3.** [S5](#erratum-s5).

  Superseded: this edition prints 2 ns (1.5 ns at 75 MHz) for all five, below the 2.5 ns of the errata sheet, and the lower printed value is kept in the CSV.

* **p. 12-4 — Spec 18 at 66 MHz: 11.5 ns, not 10.4.** [S12](#erratum-s12).

  Not corrected in this edition, which prints 10.4 ns in both 66 MHz columns.

* **p. 12-5 — Spec 45a, address hold: at least 2.5 ns.** [P4](#erratum-p4).

  Not corrected in this edition, which prints 2 ns. Mask sets 1F43G and 1G65V only. The errata sheet is dated October 1996 and speaks of 50 MHz and 66 MHz parts only; the 75 MHz columns are later than it.

* **p. 12-5 — Spec 52, RSTI hold: at least 5 ns.** [P9](#erratum-p9).

  Not corrected in this edition, which prints 2 ns. Mask sets 1F43G and 1G65V only. The errata sheet is dated October 1996 and speaks of 50 MHz and 66 MHz parts only; the 75 MHz columns are later than it.

* **p. 12-5 — Spec 42d, IPLx hold: at least 3 ns.** [P13](#erratum-p13).

  Not corrected in this edition, which prints 2 ns. Mask sets 1F43G and 1G65V only. The errata sheet is dated October 1996 and speaks of 50 MHz and 66 MHz parts only; the 75 MHz columns are later than it.

* **p. 12-5 — Specs 15, 41d, 44a, 51 at 66 MHz: 2 ns, not 1.** [S6](#erratum-s6).

  This edition prints 2 ns at 66 MHz for specs 15, 41d and 51 but still 1 ns for 44a, the address setup.

* **pp. 12-5, 12-5 — Specs 41d and 51 on leaving LPSTOP: 3 ns.** [S11](#erratum-s11).

  *p. 12-5:* Applies only to the exit from LPSTOP; otherwise 2 ns, as printed. The errata sheet gives the 3 ns for 50 MHz and 66 MHz.

  *p. 12-5:* Applies only to the exit from LPSTOP; otherwise 2 ns, as printed. The errata sheet gives the 3 ns for 50 MHz and 66 MHz.

* **p. 12-5 — Spec 17: 11 ns at 50 MHz, 9 ns at 66 MHz.** [S13](#erratum-s13).

  Already corrected in this edition: 11, 9 and 8 ns.

#### [Sec. 13 - Ordering Information and Mechanical Data](18-section-13-ordering-information-and-mechanical-data.pdf)

* **pp. 13-1, 13-3, 13-5 — The 208-pin CQFP is withdrawn.** [G4](#erratum-g4), [Addendum](#erratum-ad1).

  *p. 13-1:* This edition's ordering table already lists the PGA package only. The 240-pin CQFP that the errata sheet names as the replacement, for the MC68LC060 and MC68EC060 only, is not in this manual; its pinout was published separately (MC68060PP2) - see pin-assignments.md.

  *p. 13-3:* This page already carries a diagonal "QFP PACKAGE NOT AVAILABLE - UPDATED 3/25/98" over the drawing, the date of the addendum.

#### [Appx. D- MC68060 Instructions](22-appendix-d-mc68060-instructions.pdf)

* **p. D-11 — CPUSHP/CINVP on the instruction cache misses set 0 unless A10–A4 are zero.** [S7](#erratum-s7).

### The items, verbatim

#### Integer Instruction Processing

<a id="erratum-i11"></a>**I11** — mask sets 1F43G (MC68060, MC68LC060, MC68EC060) and 1G65V (MC68060, MC68LC060, MC68EC060).

```text
A Move to USP instruction (opcodes of $4E60-$4E67), which moves the contents of an
address register to the User Stack Pointer in Supervisor Mode, will be erroneously executed
if it is the target of a wrong-way predicted, zero-cycle conditional branch instruction.

Workarounds include:
       Do not use the MOVE An,USP instruction (opcodes = $4E60-$4E67) to load the User
       Stack Pointer - MOVEC Rn,USP ($4E7B x800) can be used as an alternative method
       to load the USP --OR--
        Do not use the MOVE An,USP instruction (opcodes = $4E60-$4E67) as the target
        instruction (first instruction at the destination) of a conditional branch.
```

<a id="erratum-i12a"></a>**I12a** — mask sets 1F43G (MC68060, MC68LC060, MC68EC060) and 1G65V (MC68060, MC68LC060, MC68EC060).

```text
 If a floating point pre-instruction exception on a fbcc instruction occurs on the same cycle
that the 68060 asserts the transfer start signal (TS) for a bus write cycle during an instruction
side tablewalk (update of the U bits in page descriptors of table descriptors), the referenced
descriptor in memory will be corrupted.

Workarounds include:
        Guarantee that no fbcc floating point pre-instruction exceptions occur --OR--
        Do not use instruction side virtual addressing --OR--
        Build all instruction side page tables with the used (U bit) set in the page and table
        descriptors.
```

<a id="erratum-i12b"></a>**I12b** — mask sets 1F43G (MC68060, MC68LC060, MC68EC060) and 1G65V (MC68060, MC68LC060, MC68EC060).

```text
 If an operand pipeline detected fault occurs on the same cycle that the 68060 asserts the
(TS) of a locked bus cycle for an instruction side tablewalk for any mode other than full-speed
bus with 0 or 1 wait states, the processor will change its outputs mid-bus cycle (after the
assertion of TS and before the assertion of TA or TEA) and drive undefined information onto
the address, attribute, data, and control buses. This can result in the bus hanging, etc.

Operand pipeline detected exceptions are:
        -   Integer divide-by-zero
        -   Check
        -   TRAPcc, TRAPV
        -   Format Error
        -   Floating point post-instruction exceptions (which can be generated on fmove
            operations register-to-memory or on fbcc instructions)

Workarounds include:
        Operate the 68060 in full-speed bus mode with 0 or 1 wait state --OR--
        Do not use instruction side virtual addressing --OR--
        Build all instruction side page tables with the used (U bit) set in the page and table
        descriptors --AND EITHER--
                Do not use the bus control register (BUSCR) to force locked bus cycles --OR--
                Guarantee that no instruction side tablewalks can occur while the BUSCR
                locked bus bit is set.
```

<a id="erratum-i13"></a>**I13** — mask sets 1F43G (MC68060, MC68LC060, MC68EC060) and 1G65V (MC68060, MC68LC060, MC68EC060).

```text
If a TRAPcc instruction is immediately followed by an instruction that does an operand read
and the operand read is either cache inhibited or gets a cache miss and these two
instructions are dispatched as a Superscalar pair and the trap condition is true, then the bus
read cycle for the instruction following the TRAPcc will occur, i.e., this bus read will not be
canceled by the fault caused by the trap instruction as it should. Additionally, if the bus is
locked for this bus read cycle due to the lock bit in the BUSCR register being asserted, the
processor will change its outputs mid-bus cycle and drive undefined information onto the
address, attribute, control buses; this can result in the bus hanging.

Workarounds include:
       If the extra bus read operations are not a problem, do not use TRAPcc instructions
       while using the BUSCR register to assert bus lock -- OR --
       Do not use TRAPcc instructions followed by operand read instructions. (NOTE: the tpf
       = trap on condition false instruction may be used, since the trap condition is never
       true).
```

<a id="erratum-i14"></a>**I14** — mask sets 1F43G (MC68060, MC68LC060, MC68EC060) and 1G65V (MC68060, MC68LC060, MC68EC060).

```text
Execution of the following 4 instruction sequence can result in processor usage of stale data:

       op.l    <ea>,Dx          % instruction modifying data register Dx
       mov.l   Dx,<mem.a>       % move of Dx to memory address "a"
       mov.l   <mem.a>,Ry       % move of the contents of memory address "a" to general register Ry
       op.l    <ea>,Ry          % instruction that has Ry as the destination register

If this four instruction sequence is dispatched to the operand pipelines as two consecutive
superscalar pairs, the copy of Ry prior to the load from memory will be erroneously used by
the "op.l ,Ry" instruction. This sequence exercises three 68060 pipeline, result forwarding
performance optimizations simultaneously; this specific combination encounters the failure.
Note that all four instructions must be ".l" for the failure to be present.

Workaround:
       Set Processor Control Register bit 5 = 1. For xF43G and xG65V masksets, PCR(5) =
       1 disables one of the specific 68060 result forwarding features, store/load bypass.
       The store/load bypass feature, which eliminates a pipeline stall in scenarios of
       successive instructions storing and loading back data from the same address, should
       have very limited performance impact on most programs.
```

<a id="erratum-i15"></a>**I15** — mask sets 1F43G (MC68060, MC68LC060, MC68EC060) and 1G65V (MC68060, MC68LC060, MC68EC060).

```text
Execution of the following 3 instruction sequence in a cache inhibited mode can result in the
68060 ignoring externally sourced read data and using internal data instead:

       mov.l <ea>,<mem.b> % move of data to memory address "b"
       {either no intervening or one intervening instruction that can execute in the secondary OEP}
       mov.l <mem.b>,Rz          % move of the contents of memory address "b" to general register Rz
       op.l     Rz               % instruction that uses Rz

If this three instruction sequence is dispatched to the operand pipelines in two consecutive
machine cycles and the cache mode is cache inhibited precise or imprecise, the data used
for Rz by the "op.l Rz" instruction will be an internal copy of the data stored to memory
location "b", not the data read from external memory by the "mov.l <mem.b>,Rz" instruction.
For example, if a program attempts to test an external memory by writing data to a location
and then immediately reading the data back from that location with this instruction sequence,
the result will be that the external memory is not tested. Note that all three instructions must
be ".l" for the failure to be present.

Workaround:
       Set Processor Control Register bit 5 = 1. For xF43G and xG65V masksets, PCR(5) =
       1 disables one of the specific 68060 result forwarding features, store/load bypass.
       The store/load bypass feature, which eliminates a pipeline stall in scenarios of
       successive instructions storing and loading back data from the same address, should
       have very limited performance impact on most programs --OR--
       Do not use cache inhibited precise or imprecise modes.
```

<a id="erratum-i16"></a>**I16** — mask sets 1F43G (MC68060, MC68LC060, MC68EC060) and 1G65V (MC68060, MC68LC060, MC68EC060).

```text
If an instruction uses a memory indirect addressing mode to specify its source and/or
destination operand, and it meets ALL of the following conditions then the next sequential
instruction may fail. Instructions which do not utilize any of the memory indirect addressing
modes are NOT affected by this errata.
       The instruction uses full-format effective addressing with memory indirection:
               - Memory Indirect Postindexed Mode
               - Memory Indirect Preindexed Mode
               - Program Counter Memory Indirect Postindexed Mode
               - Program Counter Memory Indirect Preindexed Mode                      --AND--
       The addressing mode uses a one word base displacement                      --AND--
       The addressing mode uses a two word outer displacement                     --AND--
       The instruction alignment is as follows:
                        31           16 15               0
                       | "instr word Z" | FF              |
                       | base.w         | outer.l (31:16) |
                       | outer.l (15:0) |                 |
              where:
                - "instr word Z" = 16-bits of the M68000 instruction immediately preceding
                  the full-format extension word (for standard opcodes this is the 16-bit
                  opword, for others it can be an extension word, immediate data, etc.).
                - FF = full-format word
                - base.w = one word base displacement
                - outer.l (31:16) = upper 16 bits of two word outer displacement
                - outer.l (15:0) = lower 16 bits of two word outer displacement      --AND--

       The bit pattern in outer.l (31:16) decodes as an opcode with multiple extensions.

  The failure mode under this scenario is unpredictable - possible failures include processor
  lockup, unexpected exceptions and data corruption.

  Workarounds include:
         Avoid using memory indirect addressing modes. Note: newer compilers such as
         Greenhills, PCC, GNU, or Diab, do not emit memory indirect addressing modes.
                --OR--
             If memory indirect addressing modes must be used, either:
                    - Make all base displacements long in size (avoid word base displacements)
                            -- OR --
                    - Make all outer displacements word in size (avoid 32-bit outer
                      displacements).
                            -- OR --
                    - Follow each instance of an instruction with memory indirect addressing with
                      a "TPF" instruction.
```

#### Floating Point Instruction Processing

<a id="erratum-f5"></a>**F5** — mask sets 1F43G (MC68060, MC68LC060, MC68EC060) and 1G65V (MC68060, MC68LC060, MC68EC060).

```text
An FMOVE.P instruction, register-to-memory, using a dynamic k-factor can erroneously set
the accrued overflow and inexact FPSR bits.

  The execution of an FMOVE to packed decimal destination format with dynamic k-factor
  causes an unimplemented data type exception, invoking the 060SP emulation software
  package to perform the operation. If the source operand would overflow in double precision
  mode, the OVFL, AOVFL, and AINEX bits in the FPSR are erroneously set by the hardware
  (the 060SP cannot restore the accrued history bits, since they are "sticky" and could have
  been set by operations prior to the FMOVE.P).
```

<a id="erratum-f6"></a>**F6** — mask set 1F43G (MC68060, MC68LC060, MC68EC060).

```text
Execution of the following five instruction sequence on the 68060 MAY result in the
processor loading erroneous data into a floating point (FP) data register and/or result in an
unexpected floating point exception:

             F<op.A>                          % where F<op.A> is a FP opcode with FPreg destination and with
execution time
                                      % greater than or equal to 3 cycles
             MOVL {mem}->Ax           % move long instruction loading Ax from memory
             MOVL {mem}->Ay           % move long instruction loading Ay from memory
             F<op.B> (Ax)                     % any FP opcode using Ax to reference memory
             <op.C> (Ay)                      % any opcode using Ay to reference memory

  where:

  F<op.A> = any floating point instruction with FPreg destination which takes 3 or more cycles
  to            execute AFTER any memory operand is transferred to the floating point unit.
                These instructions are:

                       FADD, FSADD, FDADD, FSUB, FSSUB, FDSUB, FMUL, FSMUL, FDMUL,
                       FSGLMUL, FDIV, FSDIV, FDDIV, FSGLDIV, FSQRT, FSSQRT, FDSQRT,
  FINT,                FINTRZ, instructions with a memory or FPreg source operand of any data
  type, or

                       FABS, FCMP, FMOVE (into FPreg), FNEG, or FTST instructions if the source
                       operand is an integer - requiring conversion to FP

           MOVL           = for this errata case, this second instruction must load the 32-bit address
  register used                in the F<op.B> instruction

  MOVL          = for this errata case, this third instruction must load the 32-bit address register
  used in                   the <op.C> instruction

F<op.B> = any FP instruction in the 68060 instruction set that can access (read or write) an
              operand from memory using any form of address register indirect addressing
              mode

<op.C> = any instruction in the 68060 instruction set (integer or floating point) that can
access              (read or write) an operand from memory using any form of address
register indirect           addressing mode

This errata is due to an error in the 68060 operand execution pipeline control logic for "result
forwarding". This logic implements a performance optimization that "forwards" the data from
memory on an address register (long word) load to a subsequent instruction without incurring
a "stall" (delay) to write the data from memory into the address register and read the address
register back for the subsequent instruction.

In the five instruction sequence listed above, the value of the memory operand being loaded
into address register (Ay) MAY be incorrectly forwarded as the base address for the memory
access made by F<op.B>, (the correct value to be forwarded for F<op.B> is the value of the
memory operand being loaded into address register (Ax)). When this error in register
forwarding occurs, an incorrect memory address will be used to access the memory location
specified in the F<op.B> instruction, and erroneous data will be stored into F<op.B>'s
destination FPreg or memory location (data corruption). An unexpected FP exception may
also occur. Rare cases can generate an unexpected FP exception even though correct data
is stored into F<op.B>'s destination FPreg or memory location.

This errata will fail as described for cases where the initial F<op.A> instruction takes 4 or more
cycles to execute (DIV, SQRT, or any of the listed instructions with an integer source
operand). However, an additional condition must be met for this errata to fail where the initial
F<op.A> takes exactly 3 cycles to complete execution - F<op.A> and MOVL must be
dispatched internally as a "superscalar pair" by the 68060's internal, superscalar instruction
dispatch hardware. A 3-cycle F<op.A> instruction which specifies a memory source operand
cannot by dispatched for superscalar execution with the subsequent MOVL instruction (which
also specifies a memory source operand).

This failure is present only in 68060 devices with on-chip floating point unit; 68EC060's and
68LC060's are NOT effected. Floating point instruction processing, as documented in the
five instruction sequence above, is required for the failure to occur.

Workaround:
      A work-around for all cases of this errata is to insert a NOP (or other 68060 pipeline
      synchronization instruction) after the F<op.A> instruction in the five instruction
      sequence described above. This will always ensure that the F<op.A> finishes
      execution before the execution of the subsequent MOVL instruction begins, and the
      error in the "result forwarding" logic will never be encountered.

        Disabling superscalar dispatch in the 68060 Processor Configuration Register (setting
        PCR(0)=0) will insure that no 3-cycle F<op.A> instruction can incur this errata. It
        significantly reduces the number of errata occurrence scenarios, but does not
eliminate        the F<op.A> =greater than or equal to 4 cycles (DIV, SQRT, or any of the
listed instructions with an integer source operand) scenarios.
```

#### Exception Processing

<a id="erratum-e2"></a>**E2** — mask sets 1F43G (MC68060, MC68LC060, MC68EC060) and 1G65V (MC68060, MC68LC060, MC68EC060).

```text
An address error exception caused by an exception vector table entry containing an odd byte
address for any type of exception, except access error and address error, will experience
erroneous generation of the vector table address for the address error. This erroneous
address will result in transfer to an unpredictable address (PC) for the first instruction of the
address error exception handler, and subsequently result in an unexpected exception, data
corruption, the generation of a double-bus error, or other failure mode. Note, an address

 error on the PC fetch for an access fault or address error exception results in a double-bus
 error.

 Workaround:
       Ensure that all exception vectors in the exception vector table are aligned to an even
       byte address.
```

#### Hardware

<a id="erratum-h4"></a>**H4** — mask sets 1F43G (MC68060, MC68LC060, MC68EC060) and 1G65V (MC68060, MC68LC060, MC68EC060).

```text
In systems with at least one alternate master which asserts only BB and not TS during bus
tenure the 68060 may incorrectly take over bus mastership. This occurs if BG is asserted to
both the alternate master and 060 where the alternate master had, at some time in the past,
used the bus, relinquished the bus and started to use the bus again with no intervening bus
cycles that assert TS. In this case, the 060 may run bus cycles if an internal request is
pending without waiting for the alternate master to finish using the bus and negate BB.

 The following timing diagram will illustrate this case.

                            |    |    |    |    |    |    |    |
         _____             ______________________________________
         AM_TS              |    |    |    |    |    |    |    |
         _____             ____________    |    |    |    |    |
         AM_BG              |    |    |\_________________________
         _____              |    | _________    |    |    |    |
         AM_BB             _______/   |    |\____________________
         ________          ______________________    |    |    |
         68060_BG           |    |    |    |    |\_______________
         ________          ________________________________    |
         68060_BR           |    |    |    |    |    |    |\____/
         ________          ________________________________    |
         68060_TS           |    |    |    |    |    |    |\____/
 Workarounds include:
         Have the alternate master assert TS when it starts bus cycles
                 --OR--
         Assure that the bus grants to an alternate master and 68060 are mutually exclusive
                 --OR--
         Do not assert BG to the 68060 until the alternate master is done using the bus.
```

<a id="erratum-h5"></a>**H5** — mask sets 1F43G (MC68060, MC68LC060, MC68EC060) and 1G65V (MC68060, MC68LC060, MC68EC060).

```text
RSTI must be asserted for a minimum of 11 BCLK periods (instead of spec'ed value of 10
clocks) to properly reset the 68060.
```

<a id="erratum-h6"></a>**H6** — mask sets 1F43G (MC68060, MC68LC060, MC68EC060) and 1G65V (MC68060, MC68LC060, MC68EC060).

```text
In a multiple master system with the debug mode turned on (EDEBUG set in PCR register),
where the 68060 implicitly owns the bus, the 68060 may erroneously drive the data bus for
one clock after the clock in which bus grant is negated. (Although this can happen during
the first clock of tenure by the alternate master, it is unlikely an alternate master will be
transferring data during this clock.).

 Workarounds include:
         Do not set the EDEBUG bit in PCR register to enable debug mode --OR--
         Do not allow the 68060 to implicitly own the bus while debug mode is enabled --OR--
         Do not simultaneously negate bus grant to the 68060 (while the 68060 implicitly
         owns the bus) and assert bus grant to the alternate master, but insert an extra clock
         in which bus grant is negated to both the 68060 and alternate master --OR--
         Guarantee the alternate master cannot drive the data bus during the first two clocks
         of its bus tenure.
```

#### JTAG

<a id="erratum-j2"></a>**J2** — mask sets 1F43G (MC68060, MC68LC060, MC68EC060) and 1G65V (MC68060, MC68LC060, MC68EC060).

```text
The HIGHZ instruction does not set chip outputs to the high impedance state on xF43G and
xG65Vs. The debug pipe control mode HIZ instruction ($0D) also does not isolate chip
inputs and tristate chip outputs.
```

<a id="erratum-j3"></a>**J3** — mask sets 1F43G (MC68060, MC68LC060, MC68EC060) and 1G65V (MC68060, MC68LC060, MC68EC060).

```text
When the TAP state machine is operated through the rising-edge of TCK leaving the
CaptureDR state, all boundary scan registers will conduct a sample or capture operation.
Since all output registers are of type BC_2, the sample for the output registers should
capture the known data held in the Update register. The operation of the EXTEST
instruction does not meet this specified 1149.1 functionality.

 For the xF43G and xG65V mask sets, the boundary scan elements which are associated
 with the output signals of the Data Bus (D[31:0]) will incorrectly sample undefined data
 instead of the known Update register data. Any sampled information that is shifted out and
 associated with these cells should be ignored (don't cared). These cells are listed in Chapter
 9 of the User's Manual in table 9.3 as boundary scan bit locations: 142, 144, 147, 149, 151,
 153, 156, 158, 160, 162, 165, 167, 169, 171, 174, 176, 178, 180, 183, 185, 187, 189, 192,
 194, 196, 198, 201, 203, 205, 207, 210, and 212.

 Note: This is only a problem during the EXTEST instruction and does not affect operation of
 the SAMPLE instruction.
```

<a id="erratum-j4"></a>**J4** — mask sets 1F43G (MC68060, MC68LC060, MC68EC060) and 1G65V (MC68060, MC68LC060, MC68EC060).

```text
Specified 1149.1 functionality is not met for any instruction that operates the boundary scan
register (EXTEST, SAMPLE/PRELOAD, LPSAMPLE) while the 68060 is in the functional
LPSTOP state and the internal processor clock is stopped. {Note: LPSTOP state is indicated
with a value of $16 on the processor status signals (PST[4:0]).}

 When the TAP state machine is operated through the rising-edge of TCK leaving the
 CaptureDR state, the boundary scan register associated with the CLK input pin should
 conduct a sample or capture operation of the logic value applied at the signal pin. For xF43G
 and xG65V mask sets, the boundary scan element associated with the CLK input pin will
 sample a fixed value of logic 0 instead of the clock pin value if the clock is stopped and will
 sample the clock pin value if the clock is not stopped. Any sampled information that is
 associated with this cell when shifted out should be ignored (don't cared). This cell is listed in
 Chapter 9 of the User's Manual in table 9.3 as boundary scan bit location: 73.
```

#### Parametric

<a id="erratum-p4"></a>**P4** — mask sets 1F43G (MC68060, MC68LC060, MC68EC060) and 1G65V (MC68060, MC68LC060, MC68EC060).

```text
Address input hold time for spec 45a is out of spec by 0.5ns. Therefore, addresses must be
held for at least 2.5ns.
```

<a id="erratum-p9"></a>**P9** — mask sets 1F43G (MC68060, MC68LC060, MC68EC060) and 1G65V (MC68060, MC68LC060, MC68EC060).

```text
The input hold time specification (spec 52) of 2ns for RSTI is marginal. RSTI should be held
valid for at least 5ns after the rising edge of BCLK.
```

<a id="erratum-p12"></a>**P12** — mask sets 1F43G (MC68060, MC68LC060, MC68EC060) and 1G65V (MC68060, MC68LC060, MC68EC060).

```text
 The time from BCLK to output at high impedance for D[31:0], CIOUT, LOCK, LOCKE, R/W,
SIZ[1:0], TS, TLN[1:0], TM[2:0], TT[1:0], UPA[1:0], and BS[0:3] (Specs 21 and 38) are out of
spec. For 50MHz parts the BCLK to output at high impedance spec should be lengthened
from 12ns to 18ns.
```

<a id="erratum-p13"></a>**P13** — mask sets 1F43G (MC68060, MC68LC060, MC68EC060) and 1G65V (MC68060, MC68LC060, MC68EC060).

```text
 The time from CLK to IPLx invalid (interrupt input hold time), spec 42d, is marginal. IPLx
inputs should be held valid for at least 3ns after the rising edge of CLK.
```

#### General Information

<a id="erratum-g3"></a>**G3** — mask sets 1F43G (MC68060, MC68LC060, MC68EC060) and 1G65V (MC68060, MC68LC060, MC68EC060).

```text
LPSTOP operation is sampled but not 100% production tested.
```

<a id="erratum-g4"></a>**G4** — mask set 2G59Y (MC68LC060, MC68EC060).

```text
The 68060 surface mount package has been changed from a 208 pin CQFP to a 240 pin
CQFP.     Pinouts for the new package are available on the World Wide Web at
http://www.mot.com/hpesd. Only the 68LC060 and 68EC060 products will be offered in this
240 pin CQFP; the full 68060 with FPU will only be offered in the PGA package.
```

#### Spec Changes (These anomalies will NOT be changed in future mask sets)

<a id="erratum-s1a"></a>**S1a** — every mask set (specification change).

```text
 If two or more virtual addresses are mapped to the same physical address where at least
one of the mappings is copyback and at least one of the mappings is writethrough, and if
references using different mappings can occur within a sequence of 8 consecutive
instructions such that the first instruction performs a write in copyback mode and a
subsequent instruction performs a read in writethrough mode, data corruption may occur.
```

<a id="erratum-s1b"></a>**S1b** — every mask set (specification change).

```text
 If two or more virtual addresses are mapped to the same physical address where at least
one of the mappings is copyback and at least one of the mappings is writethrough, and if a
pair of instructions are dispatched to the 68060 pipeline as a superscalar pair such that the
first instruction loads data from memory to a general register Ry and the second instruction of
the pair uses Ry (invoking a result forwarding optimization), and if the virtual address of the
load operation is mapped as writethrough to a line (physical address) resident in the data
cache with its dirty bit set (previously referenced through a VA with copyback mapping), the
execution of the second instruction uses erroneous data for Ry, resulting in data corruption.

 Workaround:
       Do not simultaneously map a given physical location as both copyback and
       writethrough
       --AND--
       If switching the mapping of a physical location from copyback to writethrough,
       guarantee that the DCache dirty bit for the location is reset, by either executing a
       CPUSH or CINV instruction to that address.
```

<a id="erratum-s2"></a>**S2** — every mask set (specification change).

```text
If a non-cacheable reference hits in the instruction cache (that is, an instruction cache
reference with a cache-mode-mismatch), then the matching instruction cache line, which
should be invalidated, may not be invalidated, and another instruction cache line may be
erroneously invalidated. Note: unless software is depending on the cache-mode-mismatch
condition described above to automatically invalidate an instruction cache entry prior to
modifying code space, this condition will not result in failure.

 Workarounds:
       Never map a given instruction physical location as both cacheable (either copyback
       or writethrough) and non-cacheable (either non-cacheable precise or non-cacheable
       imprecise)
        -- OR --

        Never have an instruction cacheable mapping and non-cacheable mapping active at
        the same time -- AND --
        When switching from using the cacheable mapping to the non-cacheable mapping or
        from using the non-cacheable mapping to the cacheable mapping, all physical
        locations in these mappings that may be in the instruction cache must be invalidated
        with either the CINV or CPUSH instruction.
```

<a id="erratum-s3"></a>**S3** — every mask set (specification change).

```text
The nominal resistance and temperature coefficient of the internal die resistor connected
 across the thermal sensing pins (THERM1, THERM0) as listed in the User's Manual (rev. 1)
 on page 2-16 is incorrect. The correct value for the temperature coefficient is approximately
 2.8 ohms/ degree C. The correct value for the nominal resistance is approximately 780
 ohms at 25 degrees C.
```

<a id="erratum-s4"></a>**S4** — every mask set (specification change).

```text
The CLKEN input setup time specification (spec 55) listed in the data book is incorrect. The
CLKEN input setup time should be specified as 8ns at 50MHz and 7ns at 66MHz.
```

<a id="erratum-s5"></a>**S5** — every mask set (specification change).

```text
Output hold times listed in the data book are incorrect. The minimum output hold time
specification (specs 12, 19, 58, 60, and 62) is 2.5ns, not 3ns.
```

<a id="erratum-s6"></a>**S6** — every mask set (specification change).

```text
Certain input setup times at 66MHz listed in the data book are incorrect. The input setup
times for data (spec 15), IPL (spec 41d), address (spec 44a), and RSTI (spec 51) are 2ns,
not 1ns.
```

<a id="erratum-s7"></a>**S7** — every mask set (specification change).

```text
If a CPUSHP or CINVP instruction that targets the instruction cache uses an effective
 address that does NOT have address bits [10:4] = 0000000, then lines from the addressed
 page in set 0x0 of the instruction cache will NOT be cleared. This means for 4K pages, lines
 0x0 and 0x800 of the addressed page will not be cleared if in the instruction cache; and for
 8K pages, lines 0x0, 0x800, 0x1000, and 0x1800 of the addressed page will not be cleared
 if in the instruction cache.

 If the CPUSHP or CINVP instruction that targets the instruction cache uses an address that
 DOES have address bits [10:4] = 0000000, then the instruction functions correctly (all
 instruction cache lines from the addressed page will be cleared).

 Workaround: Force effective address bits [10:4] = 00000000 for any CPUSHP or CINVP
 instruction that targets the instruction cache.
```

<a id="erratum-s8"></a>**S8** — every mask set (specification change).

```text
If SNOOP is asserted during a reset exception, between the time RSTI negates and the bus
request for the fetch of the initial stack pointer at address 0x0 occurs, the address generation
for the fetch of the initial program counter may be corrupted (resulting in a fetch from address
0x0 instead of address 0x4). The failure manifestation under this scenario is unpredictable
(possible failures include unexpected exceptions or data corruption).

 Workaround:
       Do not assert SNOOP to the 68060 during reset exception processing.
```

<a id="erratum-s9"></a>**S9** — every mask set (specification change).

```text
If a bus error (TEA) occurs on a cache inhibited instruction prefetch, and this prefetch is
discarded due to a previous change-of-flow instruction, a bus error exception may be
erroneously taken when it should have been discarded.

 Background: Bus errors for prefetchs of instructions beyond a change-of-flow instruction are
 specified to be ignored if the change-of-flow is taken. This may be an issue for some
 systems if the change-of-flow is the last instruction on the last page of virtual memory.

 The scenario/instruction sequence required to create this erroneous reporting of a bus error
 exception on instruction fetch has a very small probability of occurrence (the 060 instruction
 buffer FIFO queue must be full of instructions, the change-of-flow instruction must be an
 entry in the buffer, followed by an instruction located at a cache inhibited address that
 encounters a TEA, followed by a specific combination of operand pipeline bus activity and
 entries being present in the branch cache).

 Workarounds include:
        Do not generate TEAs on cache inhibited instruction fetch accesses     --OR--
        Have access error exception handlers recognize that an unexplained instruction fetch
        bus error could have occurred due to a TEA on a cache inhibited address (that
        should have been ignored due to a change-of-flow) very near in location to the PC
        value reported in the exception stack frame.
```

<a id="erratum-s10"></a>**S10** — every mask set (specification change).

```text
 If a bus error (TEA) occurs on a bus write operation while the 68060 is emptying the store
buffer or push buffer, during a specific "one-cycle window" of pipeline instruction processing,
the access error exception for the TEA will be delayed and not taken until the next 060
exception occurs.

 The scenario/instruction sequence required to create this delayed TEA exception has a very
 small probability of occurrence (a store buffer TEA or push buffer TEA indication presented to
 the 060 pipeline on exactly the same cycle as a pipeline cancel takes place due to "wrong-
 way branch prediction"). If this happens, a pending exception internal control flip-flop is not
 set and no immediate exception is initiated. The occurrence of the store buffer or push
 buffer TEA is captured in an 060 internal "fault-type register" such that the resulting access
 error will be recognized at the time of the next 060 exception. System designs that have
 implemented address/data capture logic external to the 68060 to recover from store buffer
 TEA exceptions (see 68060 User's Manual, section 8.4.6) are vulnerable to this errata.

 Workarounds include:
        Do not generate TEAs on 060 bus writes       --OR--

        If operating in write-through cache mode and TEAs on store buffer bus writes are
        necessary, disable the store buffer --OR--

        If operating in copyback cache mode and TEAs on bus writes are necessary, do not
        generate TEAs on push buffer/line writes.
```

<a id="erratum-s11"></a>**S11** — every mask set (specification change).

```text
 The input setup times for interrupt (spec 41d) and reset (spec 51) listed in the data book are
incorrect when, and only when, leaving the LPSTOP state. The IPL inputs and the RSTI
input must be valid at least 3ns before CLK, at both 50MHz and 66MHz, for the exit from
LPSTOP scenario. For normal, non-LPSTOP conditions, the input setup times for interrupt
(spec 41d) and for reset (spec 51) are 2ns.
 Should the interrupt input setup time or the reset input setup time specifications listed above
 be violated during the LPSTOP state, the processor may initiate LPSTOP "exit execution"
 (asserting IPEND for interrupt, begin exception processing for reset) and resume bus cycle
 operations one clock later than during normal, non-LPSTOP, interrupt or reset operations.
```

<a id="erratum-s12"></a>**S12** — every mask set (specification change).

```text
 Clock-to-output valid times listed in the data book for data (D[31:0]) pins at 66MHz are
incorrect. The "BCLK to Data Out Valid" time (spec 18) is 11.5ns, not 10.4ns, at 66MHz.
```

<a id="erratum-s13"></a>**S13** — every mask set (specification change).

```text
 The BCLK to Data-In High Impedance specification (spec 17), read followed by write, listed in
the data book for data (D[31:0]) pins is more restrictive on a board design (7ns at 50MHz and
66MHz) than the 68060 requires. The new spec 17 values are 11ns at 50MHz and 9ns at
66MHz.
```

<a id="erratum-s14"></a>**S14** — every mask set (specification change).

```text
 The power dissipation value listed in the data book (30mW) when the processor is in
LPSTOP mode with the CLK stopped low is incorrect. Power dissipation may be as high as
175mW at 3.465V. The only specification change is power dissipation during LPSTOP mode
when the clock is stopped. The part is in spec during normal mode or LPSTOP mode when
the clock is running.

 .
```

#### Addendum to MC68060 User Manual (MC68060UMAD/AD, 25 March 1998)

<a id="erratum-ad1"></a>**Addendum** — MC68060, MC68LC060 and MC68EC060.

> The 208-pin CQFP package (Case Number 994-01) described in Page 13-3 of the User’s Manual is no longer being offered. This applies to the MC68060, MC68EC060 and MC68LC060.

<!-- make-errata.py: end -->

## Where the source contradicts itself

Nothing below is corrected in the split; the CSVs correct only what the errata correct.

### Specifications

* **Specification 41d prints `IPL≈`.** The overbar font sets the x of IPLx with the code
  point for "≈", as in the MC68040 manual; it is read as an x.
* **Output note 2 sends specs 11, 11a, 40 and 40a to "Note 5"**, but those rows carry
  marker 4, and note 4 is the one about them. Note 5 is about specification 50.
* **Three notes have no marker in their table**: the clock table's note 3 ("CLK may be
  stopped LOW") and the output table's notes 1 (the 130 pF derating) and 3 (what BCLK is).
  `ac-table-notes.csv` says so in `applies_to`.
* **Specification 22a is printed "TA, Valid to BCLK"**, with a stray comma.
* **The hold rows set their empty cells with an en dash** where the rest of the tables use
  an em dash; both are written `—`.
* **The leakage currents are printed in "mA"** with the m in the Symbol font, which is µ:
  microamps, and the CSV says µA.
* **The 75 MHz grade has no MC68060 power column.** The ordering table of §13.1 offers 75
  MHz in the MC68LC060 and MC68EC060 only, and the power table agrees.

### The boundary-scan description (§9.1.6)

* **It names three pins `JTAGENB`**: T4, labelled JTAG on the drawing, and F15 and S10,
  which the drawing and its power table make internal-logic grounds. Its
  `COMPLIANCE_PATTERNS` requires all three low for IEEE 1149.1 operation, which two ground
  pins always are.
* **Its power vectors list 25 EVDD, 25 EVSS, 16 IVDD and 16 IVSS pins**, where the grid
  array's power table lists 18 internal grounds; the two missing are F15 and S10 above.

### Outline, captions and pages

* **The outline has no entry for Appendix A and spells Appendix D "Insturctions".**
* **The list of illustrations is out of date for Section 12.** It still gives the
  replaced section's figures, 12-12 to 12-20, and none of the new section's 12-1 to 12-8;
  their bookmarks take the body's captions.
* **Figure 12-6's note runs off the right edge of the page**, ending "TLN1, TLN".
* **A footnote marker is set solid against a caption** — "Bit Field Execution Times1" —
  and is dropped from the bookmark.
* **Appendix B renames MDIS as JS0 on the MC68EC060**, "for boundary scan purposes only";
  Appendix A says the MC68LC060 is 100% pin compatible. The pin table notes both.

## Reproducing everything

```sh
python3 split-mc68060um.py      # the 23 part PDFs and their outlines
python3 make-errata.py          # the errata and addendum, as comments in the parts
python3 make-spec-csv.py        # the five CSVs, errata applied
python3 check-spec-csv.py       # re-reads the part and checks them
python3 make-figure-svg.py      # Figures 12-1 to 12-8
python3 make-figure-pages.py    # the figure pages
python3 make-pin-assignments.py # the pin assignments of all four packages
```

`split-mc68060um.py` needs `pdftk` and `pdftotext`; the others need `mutool` and
`pdftotext`. `split-mc68060um.py`, `make-spec-csv.py` and `make-pin-assignments.py` read
`../MC68060UM.pdf`, which is not in this repository, and the pin script also reads
`../MC68060PP2.pdf`, `../MC68060ZUPOD.pdf` and `../MC68060CO.pdf`. `make-errata.py` reads the parts and the
two errata documents, `../MC68060DE.pdf` and `../MC68060UMAD.pdf`; `check-spec-csv.py`
reads the tracked part, and the errata sheet if it is there. Splitting rebuilds the parts
without their comments; `split-mc68060um.py` runs `make-errata.py` afterwards when the
errata documents are present. Running `make-errata.py` again replaces its own comments and
reproduces the parts byte for byte.
