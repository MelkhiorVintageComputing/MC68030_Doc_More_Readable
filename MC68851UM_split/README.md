# MC68851 Paged Memory Management Unit User's Manual — split by section

`MC68851_PMMU_Users_Manual_3ed_1988.pdf` is Motorola's user's manual for the MC68851
PMMU, the paged memory management unit that gives the MC68020 virtual memory, and the
last member of the family not yet covered in this repository. The cover reads
`M68851UM/AD REV2` and **Third Edition**; the title page reads **Second Edition** (see
below). It was published by Prentice Hall, © 1989, 1988, and printed 4/93. The PDF has
356 pages.

The PDF is a paper scan carrying an OCR text layer (Adobe Paper Capture). It has no outline,
and no vector content: every figure is an image. So everything here was rebuilt from the
page itself. The outline comes from the printed contents and lists, each entry checked
against its body page. The tables were transcribed by eye from page renderings and then
checked against the OCR. The timing diagrams were measured off 300 dpi renderings of the
foldout sheets bound at the back of the book.

The source PDF is **not** in this repository. See the [root README](../README.md) for how
to identify the right file. No errata sheet or documentation clarification for the
MC68851 was available, so nothing here is corrected: every value and title is as printed,
and the defects found are listed [below](#where-the-source-is-not-what-it-says-it-is).

## The parts

| File | PDF pages | Printed | Pages | Bookmarks |
|---|--:|---|--:|--:|
| [`00-front-matter.pdf`](00-front-matter.pdf) | 1–4 | cover, tab index, title page, copyright | 4 | 1 |
| [`01-table-of-contents.pdf`](01-table-of-contents.pdf) | 5–14 | v…xiv | 10 | 1 |
| [`02-list-of-illustrations.pdf`](02-list-of-illustrations.pdf) | 15–19 | xv…xix | 5 | 1 |
| [`03-list-of-tables.pdf`](03-list-of-tables.pdf) | 20 | xx | 1 | 1 |
| [`04-section-01-introduction.pdf`](04-section-01-introduction.pdf) | 21–30 | 1-1…1-10 | 10 | 14 |
| [`05-section-02-overview-of-system-operation.pdf`](05-section-02-overview-of-system-operation.pdf) | 31–36 | 2-1…2-6 | 6 | 10 |
| [`06-section-03-signal-description.pdf`](06-section-03-signal-description.pdf) | 37–46 | 3-1…3-10 | 10 | 36 |
| [`07-section-04-bus-operation-description.pdf`](07-section-04-bus-operation-description.pdf) | 47–114 | 4-1…4-68 | 68 | 115 |
| [`08-section-05-address-translation.pdf`](08-section-05-address-translation.pdf) | 115–146 | 5-1…5-32 | 32 | 87 |
| [`09-section-06-instruction-set-processor.pdf`](09-section-06-instruction-set-processor.pdf) | 147–164 | 6-1…6-18 | 18 | 88 |
| [`10-section-07-protection.pdf`](10-section-07-protection.pdf) | 165–182 | 7-1…7-18 | 18 | 28 |
| [`11-section-08-breakpoints.pdf`](11-section-08-breakpoints.pdf) | 183–188 | 8-1…8-6 | 6 | 12 |
| [`12-section-09-coprocessor-interface.pdf`](12-section-09-coprocessor-interface.pdf) | 189–222 | 9-1…9-34 | 34 | 86 |
| [`13-section-10-access-level-control-interface.pdf`](13-section-10-access-level-control-interface.pdf) | 223–230 | 10-1…10-8 | 8 | 19 |
| [`14-section-11-operation-timings.pdf`](14-section-11-operation-timings.pdf) | 231–244 | 11-1…11-14 | 14 | 9 |
| [`15-section-12-electrical-specifications.pdf`](15-section-12-electrical-specifications.pdf) | 245–256 | 12-1…12-12 | 12 | 12 |
| [`16-section-13-ordering-information-and-mechanical-data.pdf`](16-section-13-ordering-information-and-mechanical-data.pdf) | 257–258 | 13-1…13-2 | 2 | 4 |
| [`17-appendix-a-instruction-set.pdf`](17-appendix-a-instruction-set.pdf) | 259–288 | A-1…A-30 | 30 | 18 |
| [`18-appendix-b-hardware-considerations.pdf`](18-appendix-b-hardware-considerations.pdf) | 289–310 | B-1…B-22 | 22 | 29 |
| [`19-appendix-c-software-considerations.pdf`](19-appendix-c-software-considerations.pdf) | 311–335 | C-1…C-25 | 25 | 24 |
| [`20-tab-index-and-colophon.pdf`](20-tab-index-and-colophon.pdf) | 336 | tab index, "Printed in USA 4/93" | 1 | 1 |
| [`21-timing-diagram-foldouts.pdf`](21-timing-diagram-foldouts.pdf) | 337–354 | Foldout-1…Foldout-9, each with its blank back | 18 | 10 |
| [`22-back-matter.pdf`](22-back-matter.pdf) | 355–356 | inside and outside back cover | 2 | 1 |

There are 356 pages in and 356 pages out, and 607 bookmarks:

- 23 part roots;
- 376 paragraph headings;
- 196 figure and table captions (170 figures and 26 tables);
- the 12 instruction descriptions of Appendix A.

The manual has no index. Its Section 12 timing diagrams are printed on nine foldout
sheets after Appendix C rather than in the section, so they get a part of their own. Each
foldout has its own bookmark, and the [redrawn figures](#the-redrawn-figures) bring them
back beside their tables.

## How the outline was rebuilt

[`split-mc68851um.py`](split-mc68851um.py) does the whole job from the PDF:

- **Folios.** The printed page number of every body page is read back from its running
  footer where the scan kept one. That covers 289 of the 315 body pages, and all of them
  agree with the page map, so "12-4 → PDF page 248" is measured rather than assumed.
- **Paragraph headings** come from the table of contents. Each of the 376 is verified by
  finding its paragraph number at the head of a line on the page it claims. None had to
  be relocated or rejected.
- **Captions** take their titles from the List of Illustrations and the List of Tables,
  which set each title on one line. The body wraps long captions and sometimes runs two
  side by side. Each caption is then located on its body page, so its bookmark lands on
  the caption itself:
  - 184 were found in the text layer;
  - 3 were lost from the OCR and were confirmed on the page image;
  - 9 are the foldouts.

  Where the list and the body disagree in wording, the body is used. Where the list
  misprints a word the body has right, the list's word is corrected (see below).
- **OCR damage.** The scan's habitual misreadings are undone before anything is compared:
  `8` for B, `S` for 6, `O` and `o` for 0, `I` and `l` for 1, and words broken by a stray
  space.

## The Section 12 electrical specifications

| File | Rows | What is in it |
|---|--:|---|
| [`ac-electrical-specifications.csv`](ac-electrical-specifications.csv) | 126 | §12.5 clock input and §12.6 all bus operations, at 12.5, 16.67 and 20 MHz |
| [`ac-table-notes.csv`](ac-table-notes.csv) | 21 | notes a to v printed under the AC tables (there is no note t) |
| [`table-12-1-reference-summary.csv`](table-12-1-reference-summary.csv) | 29 | Table 12-1, the manual's own index of the AC specifications by signal |
| [`dc-electrical-specifications.csv`](dc-electrical-specifications.csv) | 15 | §12.1 maximum ratings, §12.2 thermal characteristics, §12.4 DC characteristics |

`ac-electrical-specifications.csv` has these columns:

| Column | Meaning |
|---|---|
| `table` | `clock` or `bus` |
| `pdf_page`, `printed_page` | where the row is printed |
| `num` | the specification number |
| `num_note` | note letters printed against the number |
| `characteristic` | the row's wording |
| `symbol` | the row's symbol |
| `mode`, `mode_note` | the table's Mode column (see note b) and any note against it |
| `unit` | the unit |
| `f12_min` … `f20_max` | the limits for the MC68851RC12, RC16 and RC20; an empty cell is the manual's em dash |
| `value_notes` | note letters printed against particular limits, as `column=letter` |
| `figures` | the table's Figure Ref. column |
| `condition` | any condition printed with the row |
| `note` | what was found wrong or odd in the row |

The values were transcribed by [`make-spec-csv.py`](make-spec-csv.py), which carries them
as data read off the page images. The OCR is too damaged to parse: it drops em dashes, reads
0 as `o`, and loses some superscript-noted cells altogether.

### How they were checked

[`check-spec-csv.py`](check-spec-csv.py) looks for reasons to distrust the transcription,
from five independent directions:

- **A. The text layer.** Each row's limits and figure references must turn up, in order, as
  a subsequence of the numbers the OCR recovers on the lines carrying the row's
  specification number.
- **B. Table 12-1.** This is the manual's second, independent statement of which
  specifications exist and which signals each constrains. Every number it cites must
  exist, and every signal a characteristic names should list that row.
- **C. Internal consistency.** Every column must have min ≤ max. The clock table's
  frequencies must agree with its cycle times and pulse widths. The limits are also
  compared across the three speed grades.
- **D. Notes and modes.** Every note marker must be defined, every note used, and every
  mode one that note b defines.
- **E. The figures.** The callouts printed on Figures 12-2 to 12-11, read separately off the
  foldouts, must match the Figure Ref. column, figure by figure.

Known source defects are listed in the checker by name with the reason. The exit status is
non-zero only for a mismatch nobody has explained. Its summary lines, abridged:

```
A.  119 of 126 rows corroborated, 7 verified by eye, 0 unexplained
B.  125 specification numbers cited, 124 exist; 3 AC numbers cited nowhere: 18, 53A, 116A
    18 signal mentions not indexed (1 explained), 4 index entries beyond the characteristic, all misfilings
C.  clock table: frequency, cycle time and pulse width agree at all three grades
    4 limit(s) rise with frequency (9A and 70 min: a skew window narrowing around zero)
D.  21 notes defined (a-v), 20 markers used; letters skipped: t
    modes used: M, MA, MS, O, OA, OS, T, X; defined by note b but never used: MX
E.  every figure's callouts against the Figure Ref. column; 6 known disagreements
0 unexplained
```

The seven rows verified by eye are those where the OCR dropped one or more noted cells
(95, 110, 115, 116, 121, 124A, 124B). Each was re-read on the image.

## The redrawn figures

| Figure | Page | |
|---|---|---|
| [Figure 12-2](figure-12-02-clock-input-timing.md) | Clock Input Timing Diagram | [SVG](figure-12-02-clock-input-timing.svg) |
| [Figure 12-3](figure-12-03-mc68851-initiated-read-cycle.md) | MC68851 Initiated Read Cycle | [SVG](figure-12-03-mc68851-initiated-read-cycle.svg) |
| [Figure 12-4](figure-12-04-mc68851-initiated-write-cycle.md) | MC68851 Initiated Write Cycle | [SVG](figure-12-04-mc68851-initiated-write-cycle.svg) |
| [Figure 12-5](figure-12-05-synchronous-mode-translation.md) | Synchronous Mode Translation | [SVG](figure-12-05-synchronous-mode-translation.svg) |
| [Figure 12-6](figure-12-06-logical-master-relinquish-and-retry.md) | Logical Master Relinquish and Retry Timing Diagram | [SVG](figure-12-06-logical-master-relinquish-and-retry.svg) |
| [Figure 12-7](figure-12-07-logical-bus-arbitration-by-asynchronous-master.md) | Logical Bus Arbitration by Asynchronous Master Timing Diagram | [SVG](figure-12-07-logical-bus-arbitration-by-asynchronous-master.svg) |
| [Figure 12-8](figure-12-08-physical-bus-arbitration.md) | Physical Bus Arbitration Timing Diagram | [SVG](figure-12-08-physical-bus-arbitration.svg) |
| [Figure 12-9](figure-12-09-cpu-space-read.md) | CPU Space Read From MC68851 or From Other Coprocessor (CLI Asserted by MC68851) Timing Diagram | [SVG](figure-12-09-cpu-space-read.svg) |
| [Figure 12-10](figure-12-10-cpu-space-write.md) | CPU Space Write to MC68851 or To Other Coprocessor (CLI Asserted by MC68851) Timing Diagram | [SVG](figure-12-10-cpu-space-write.svg) |
| [Figure 12-11](figure-12-11-reset-and-mode-select.md) | Reset and Mode Select Timing Diagram | [SVG](figure-12-11-reset-and-mode-select.svg) |

Each page shows the figure and, beside it, every specification the figure marks, at all
three speed grades, with the notes those rows carry. Each page also says where the
figure's callouts and the tables' Figure Ref. column disagree. In the manual the figures
are on foldouts at the back, some ninety pages from their tables.

The bus figures are drawn by [`make-figure-svg.py`](make-figure-svg.py) on the drawing
engine [`timingsvg.py`](timingsvg.py), which is byte-identical to the copies in the other
`_split` directories. They extend the engine with the source's three line weights:

| Weight | Signal driven by |
|---|---|
| heavy | the MC68851 |
| medium | the main processor |
| light | an external device or alternate bus master |

A key is drawn under each figure. The weights were measured, not guessed: on the 300 dpi
renderings, MC68851-driven lines are 8–10 px thick, processor lines 4–6 px and the rest
2–3 px. Edges were placed against the clock row, calibrated per foldout, in units of one
bus state (half a clock period).

Two figures are drawn differently:

- **Figure 12-2** is a single clock waveform, so it is drawn directly.
- **Figure 12-11** is in a different style in the source: a square-wave clock, unknown
  states hatched, a time axis of whole clock cycles, and no key. It is redrawn in that
  style.

Figure 12-1 (test loads) and Figure 12-12 (drive levels and test points) are circuit and
convention drawings carrying no specification numbers, and are not redrawn.

## Pin assignments

[`pin-assignments.md`](pin-assignments.md) and [`pin-assignments.csv`](pin-assignments.csv)
give the 132-pin PGA (RC suffix, Case 789B-01) by signal and as a grid, with each signal's
entry in Table 3-2. They are generated by
[`make-pin-assignments.py`](make-pin-assignments.py), which checks the grid against four
sources:

- Table 3-2: 116 signal pins, every bus at full width, plus 8 V<sub>CC</sub> and 8 GND;
- both power-pin tables (§13.2 and Table B-5);
- the OCR, which reads back 123 of the 132 labels; the other nine were re-read on the
  image;
- the prose of B.6.

## Where the source is not what it says it is

Nothing below is corrected in the CSVs or the figures. What the manual prints is what
lands there. Outline titles are the exception, since a bookmark has to be findable: where
the body's caption is right, the bookmark uses it.

### Front matter and outline

- **Edition.** The cover reads "M68851UM/AD REV2 … THIRD EDITION". The title page
  reads "Second Edition", over a copyright of 1989, 1988. The colophon dates the printing
  4/93.
- **Another manual's footer.** Every page of the contents and both lists (PDF pages 5–20,
  printed v–xx) is footed **"MC68030 USER'S MANUAL"**. The body pages say MC68851.
- **The contents number 4.3.2.4.1 as "4.2.3.4.1"**, between 4.3.2.4 and 4.3.2.4.2. The
  body page (4-32) has it right.
- **Misprints in the lists**, where the body caption has the right word:
  - "Primtiive" in the contents (9.2.2.7.2) and in the List of Illustrations (Figure
    9-10);
  - "Primtive" in the List of Tables (Table 9-3);
  - "Compuation" in the List of Illustrations (Figure B-6).
- **Titles that differ between list and body:**
  - Figure 4-42 is listed as "…Single Buffering…" where the caption reads "Example of
    Signal Buffering Requirements for Support of Concurrent Logical and Physical Bus
    Activity".
  - Table 10-2 is listed as "Access Register Status Code" where the caption reads
    "Access Status Register Code".
- **Misprints in the body:**
  - Figure B-7's caption reads "Example MC68020/MC68851 Hardware **Configurtion** with
    Logical Data Cache".
  - Figure 9-23's title reads "PSCR" for the register the manual otherwise calls PCSR.

### Section 12 and 13

- **§12.6 points at the wrong figure.** It says a CPU space access is "shown in Figure
  12-8". Figure 12-8 is physical bus arbitration; the CPU space accesses are Figures 12-9
  and 12-10.
- **No ordering information for the 20 MHz part.** §13.1 lists only the MC68851RC12
  (12.5 MHz) and RC16 (16.7 MHz). Every AC table has an RC20 column.
- **DC table:** the output-low signal list prints "PGB" for PBG.
- **Thermal table:** the unit column is headed "Rating".

### The AC tables

- **21 and 83** print an RC20 maximum of 0 against a minimum of 10 and 2. Those cannot
  both hold. The other grades print an em dash.
- **35A and 35B** are worded identically, parenthesis included. They differ only in mode
  (T against M) and in the maximum.
- **Note d** is worded for 47A alone but is also printed against 27A. Neither row's RC20
  maximum carries it.
- **Note s** says 95 "can be reduced to 35 ns or 50 ns at 16.67 and 12.5 MHz". The 50 ns
  is the unreduced 12.5 MHz limit already printed.
- **112A and 112B** print a maximum of 23 and 26 clock periods in all three columns.
- **129** reads "PAS Negated CLI Negated", without the "to".
- **86B**'s RC20 minimum is printed ".5".
- **Notes:** there is no note t. Note q is defined but no row carries it.
- **Modes:**
  - Modes OS and OA are used but note b does not define them. By analogy with MS and MA,
    they are register access by a synchronous or asynchronous master.
  - MX is defined but never used.

### Table 12-1, the reference summary

- **It cites specification 19, which does not exist**, under R/W, and omits 18 from that
  row. 18, "Clock High to R/W High (Read)", is very likely what 19 means.
- **18, 53A and 116A are cited nowhere** in the table.
- **Four specifications are filed under the wrong signal:**
  - 9B and 12A are under PAS but are DS timings;
  - 109B is under DS but is a LAS timing;
  - 116 is under CLI, where 116A ("Clock Low to CLI Asserted") is meant.
- **Seventeen more signal mentions are not indexed.** Each is listed by
  `check-spec-csv.py`.

### The timing foldouts

Each figure page gives the details. In short:

- **Figure 12-4** labels its address bus "PA0-PA31, LA0-LA8". The MC68851 has neither
  PA0–PA7 nor LA0–LA7; Figure 12-3 has "PA8-PA31, A0-A7".
- **Figures 12-3, 12-4, 12-9 and 12-10** label two rows "DSACKx". These are the first and
  second of DSACK0 and DSACK1 to be asserted.
- **Callouts against the Figure Ref. column:**
  - 120A is drawn on Figure 12-5 but cited for 12-7, which draws 120B.
  - 84 is drawn on 12-6, and its wording ends "(Logical Master Relinquish and Retry)",
    which is 12-6's title, but it is cited for 12-5 only.
  - 40B is drawn on 12-9, where the tables cite 41B.
- **47C is printed on Figure 12-7** but neither AC table has a row 47C, and Table 12-1
  does not list it.
- **Line weights:**
  - Figure 12-6 draws LBGI, an input, at the MC68851's heavy weight; Figure 12-7 draws it
    at the processor's.
  - Figure 12-11 has no key and draws LAS, an input, heavy.
- **Figure 12-8** carries the note "This depiction of LAS is inconsistent with the
  MC68851 bus cycle depicted but is included to show signal relationships when the
  MC68851 is performing a translation."

### Pin assignments

- Both power-pin tables print "**D0rD31**" for D0–D31.
- PA19's label (B1) is struck through by the dashed index line drawn through the corner
  of the grid.

## Reproducing everything

```sh
python3 split-mc68851um.py      # the 23 part PDFs and their outlines
python3 make-spec-csv.py        # the four Section 12 CSVs
python3 check-spec-csv.py       # re-reads the PDF and checks them, and the figures
python3 make-pin-assignments.py # pin-assignments.csv and .md, with their checks
python3 make-figure-svg.py      # the ten timing SVGs
python3 make-figure-pages.py    # the ten figure markdown pages
```

Run `make-figure-svg.py` before `check-spec-csv.py`, since direction E reads the SVGs.

What each script needs:

- `split-mc68851um.py`: `pdftk` and `pdftotext`;
- `check-spec-csv.py` and `make-pin-assignments.py`: `pdftotext`;
- the figure scripts: only Python.

The scripts that read the source read `../MC68851_PMMU_Users_Manual_3ed_1988.pdf`, which
is not in this repository; see the root README.
