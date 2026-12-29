# Motorola M68000 documentation — split and extracted

Nine Motorola manuals, each broken into one PDF per section so the parts can be opened
and navigated on their own, with a markdown index describing every part. Eight of them
carry further extracted material: a per-processor instruction matrix and a condition-code
reference for the programmer's reference manual, and machine-readable electrical
specifications plus redrawn timing diagrams for the MC68030 data sheet, the
MC68881/MC68882 manual, the M68000 user's manual, the MC68020, M68040 and M68060
user's manuals and the MC68851 PMMU user's manual.

**The source PDFs are not in this repository** and never will be — see
[Source documents](#source-documents) below for how to identify the exact editions
everything here was derived from.

## Contents

| Directory | Manual | Parts | Also contains |
|---|---|--:|---|
| [`MC68030UM_split/`](MC68030UM_split/) | MC68030 Enhanced 32-Bit Microprocessor User's Manual | 19 | — |
| [`M68000PRM_split/`](M68000PRM_split/) | M68000 Family Programmer's Reference Manual | 15 | instruction-support matrix, condition-code reference |
| [`MC68030EC_split/`](MC68030EC_split/) | MC68030 Electrical Specifications | 8 | specification CSVs, redrawn timing figures |
| [`MC68881UM_split/`](MC68881UM_split/) | MC68881/MC68882 Floating-Point Coprocessor User's Manual | 23 | specification CSVs, redrawn timing figures |
| [`MC68000UM_split/`](MC68000UM_split/) | M68000 8-/16-/32-Bit Microprocessors User's Manual | 19 | specification CSVs, redrawn timing figures |
| [`MC68020UM_split/`](MC68020UM_split/) | MC68020/MC68EC020 Microprocessors User's Manual | 18 | specification CSVs, redrawn timing figures |
| [`MC68040UM_split/`](MC68040UM_split/) | M68040 User's Manual (MC68040, MC68LC040, MC68EC040, MC68040V, MC68EC040V) | 22 | specification CSVs for four parts, redrawn timing figures, thermal examples rechecked, published errata attached as PDF comments, pin assignments by package |
| [`MC68060UM_split/`](MC68060UM_split/) | M68060 User's Manual (MC68060, MC68LC060, MC68EC060) | 23 | specification CSVs with the errata applied, redrawn timing figures, errata and addendum attached as PDF comments, pin assignments of four packages |
| [`MC68851UM_split/`](MC68851UM_split/) | MC68851 Paged Memory Management Unit User's Manual | 23 | specification CSVs, redrawn timing figures from the foldouts, pin assignments |

### [`MC68030UM_split/`](MC68030UM_split/README.md) — MC68030 User's Manual

The full 599-page user's manual as **19 PDFs**: front matter, table of contents, preface,
the fourteen numbered sections, Appendix A and the index. Page ranges are contiguous and
non-overlapping and account for every source page. Each part keeps its own bookmark tree,
remapped to the new page numbering, so it stays navigable alone.

The large sections are the useful ones to have separately — Section 7 (Bus Operation, 106
pages), Section 9 (Memory Management Unit, 86 pages), Section 10 (Coprocessor Interface,
76 pages) and Section 11 (Instruction Execution Timing, 62 pages).

### [`M68000PRM_split/`](M68000PRM_split/README.md) — M68000 Family Programmer's Reference Manual

The 646-page programmer's reference as **15 PDFs**: front matter, contents, the eight
numbered sections and Appendices A–C. Sections 4, 5 and 6 are the alphabetical instruction
reference and have no bookmarks at all in the source; 167 per-instruction bookmarks were
reconstructed from the page running headers so those parts can be navigated.

Also here:

- **[`INSTRUCTIONS-BY-CPU.md`](M68000PRM_split/INSTRUCTIONS-BY-CPU.md)** — which of the 196
  instructions each processor and coprocessor supports (68000, 68008, 68010, 68020, 68030,
  68040, 68881/2, 68851; CPU32 excluded), as per-CPU lists and a full cross-reference
  matrix. Built from Appendix A's Table A-1 and cross-checked against both the
  per-processor tables and the `(family)` annotation on every instruction description.
  That check turned up **10 discrepancies in the manual**, listed with the evidence —
  including two support marks Table A-1 simply drops, and a footnote marker it uses but
  never defines.

- **[`CONDITION-CODES.md`](M68000PRM_split/CONDITION-CODES.md)** — what each of the 122 MC680xx
  instructions does to the condition-code bits X, N, Z, V and C, gathered from the
  `Condition Codes:` block of every instruction description. The manual's own notation is kept —
  `U` undefined, `0` always cleared, `—` not affected — but its `*`, meaning "see the explanation
  below the table", is replaced by a note number, so the 193 asterisk cells reduce to 60 distinct
  explanations, each printed once. Cross-checked against Section 3's Table 3-18, which states the
  same facts in a different notation, and against a second extraction of the same pages; that
  turned up **18 defects in the manual**, including one cell where the two sources genuinely
  disagree, an instruction with no condition-code section at all, and a table row labelled
  `DIVS, DUVU`.

The source PDF is owner-password encrypted; the split parts are not.

### [`MC68030EC_split/`](MC68030EC_split/README.md) — MC68030 Electrical Specifications

The 19-page data sheet as **8 PDFs** following its own headings rather than numbered
sections. This is the document the user's manual's Section 13 refers you to for
everything beyond the maximum ratings.

Also here:

- **[`ac-electrical-specifications.csv`](MC68030EC_split/ac-electrical-specifications.csv)**
  — all 77 rows / 536 values of the clock-input and read/write-cycle AC tables, min and max
  for each of the five speed grades.
- **[`dc-electrical-specifications.csv`](MC68030EC_split/dc-electrical-specifications.csv)**
  — the 15-row DC table, by characteristic and signal group.
- **Seven redrawn timing diagrams** — Figures 2–8 as scalable SVG, each with a markdown page
  carrying the diagram beside the specifications marked on it, plus the generator that
  produces them.

The scan's OCR text layer is unreliable for numerals, so the values were read off the page
images and then cross-checked three ways. One value survives as an anomaly in the source
document itself: specification **#48** is the only non-monotonic limit in the tables, and
is flagged as such.

### [`MC68881UM_split/`](MC68881UM_split/README.md) — MC68881/MC68882 Coprocessor User's Manual

The 409-page floating-point coprocessor manual as **23 PDFs**: front matter, contents,
the two reference lists, the preface, the thirteen numbered sections, Appendices A and B,
the index, the timing-diagram foldout and the back cover. The source has 23 top-level
bookmarks and nothing at all below them, so all 311 sub-bookmarks were rebuilt — the
paragraph headings from the manual's own table of contents, verified one by one against
the page each claims, and the **49 instruction descriptions** in Section 4 (`FABS`
through `FTWOTOX`) from the running headers.

Also here:

- **[`ac-electrical-specifications.csv`](MC68881UM_split/ac-electrical-specifications.csv)**
  and **[`dc-electrical-specifications.csv`](MC68881UM_split/dc-electrical-specifications.csv)**
  — Section 12's timing and DC tables as data, at 16.67, 20, 25 and 33.33 MHz.
- **Four redrawn timing diagrams** — Figures 12-1 to 12-4 as scalable SVG, each with a
  markdown page carrying the diagram beside the specifications marked on it. The three
  bus-cycle figures are printed side by side on a single foldout sheet in the source.

The same reading-and-checking method was used as for the MC68030 data sheet, and it
turned up two errors in this manual: the 33.33 MHz maximum clock pulse width (66 ns)
does not fit inside the 33.33 MHz maximum cycle time (60 ns), and all three foldout
figures label specifications 11 and 11A the opposite way round from the table that
defines them.

### [`MC68000UM_split/`](MC68000UM_split/README.md) — M68000 8-/16-/32-Bit Microprocessors User's Manual

The 216-page ninth edition — the manual that covers the MC68000, MC68008, MC68010,
MC68HC000, MC68HC001 and MC68EC000 together — as **19 PDFs**: front matter, contents,
the two reference lists, the eleven numbered sections, Appendices A and B, the index and
the back cover. The source has **no outline whatsoever**, not one bookmark, so all 317
were rebuilt: the paragraph headings from the manual's own table of contents, verified
one by one against the page each claims, and 167 figure and table captions read off the
body pages rather than off the two front-matter lists — which disagree with the body in
several places.

Also here:

- **[`ac-electrical-specifications.csv`](MC68000UM_split/ac-electrical-specifications.csv)**
  — all seven of Section 10's AC tables, 158 rows and 1092 limits, at 8, 10, 12.5, 16.67
  (both the plain and the 12F part), 16 and 20 MHz.
- **[`dc-electrical-specifications.csv`](MC68000UM_split/dc-electrical-specifications.csv)**
  and **[`power-dissipation.csv`](MC68000UM_split/power-dissipation.csv)** — the maximum
  ratings, the thermal characteristics, the three DC tables and Tables 10-1 and 10-2.
- **[`ac-table-notes.csv`](MC68000UM_split/ac-table-notes.csv)** — the footnotes printed
  under each of the seven AC tables, so a figure page can print the ones its own rows
  reference.
- **Thirteen redrawn timing diagrams** — Figures 10-2 to 10-14 as scalable SVG, each with
  a markdown page carrying the diagram beside the specifications marked on it and that
  table's relevant footnotes.
- **[`table-3-4-signal-summary.md`](MC68000UM_split/table-3-4-signal-summary.md)** — the
  manual's one-page index of the bus, retyped from the page image, plus a table the source
  does not have: which of the six processors actually has each pin, with the page or
  figure every cell came from.

The same reading-and-checking method was used as for the other two, and this manual turns
out to be the most self-contradictory of the set: **specification 47 is given three
different values in three different tables**, specification 23's 16.67 MHz maximum is
printed as 550 ns where another table gives 50, §10.10 has two rows both numbered 48, and
a pull-up resistor is specified as 1.1 Ω rather than 1.1 kΩ. Twenty-nine such findings
are listed with the evidence in that directory's README.

### [`MC68020UM_split/`](MC68020UM_split/README.md) — MC68020/MC68EC020 User's Manual

The 306-page first edition as **18 PDFs**: front matter, contents, the two reference lists,
the acronym list, the eleven numbered sections, Appendix A and the index. This one is not a
scan — it has a real text layer, and it is the only manual here that arrives with an outline
of its own, 227 bookmarks reaching every paragraph heading. Those are carried through and
verified against the pages they claim, and **178 figure and table captions** are added, so a
part can be opened at a particular diagram. Page conservation is proved the strong way: the
concatenated text of the eighteen parts is byte-for-byte identical to the whole manual's.

Also here:

- **[`ac-electrical-specifications.csv`](MC68020UM_split/ac-electrical-specifications.csv)**
  — §10.3's clock-input and read/write tables, 65 rows and 520 limits at 16.67, 20, 25 and
  33.33 MHz, with [`ac-table-notes.csv`](MC68020UM_split/ac-table-notes.csv) for the
  footnotes under them.
- **[`dc-electrical-specifications.csv`](MC68020UM_split/dc-electrical-specifications.csv)**
  and **[`thermal-characteristics.csv`](MC68020UM_split/thermal-characteristics.csv)** — the
  maximum ratings, both DC tables, the thermal resistances and Tables 10-1 to 10-4.
- **Four redrawn timing diagrams** — Figures 10-2 to 10-5 as scalable SVG, each with a
  markdown page carrying the diagram beside the specifications marked on it. Figure 10-1
  defines the measurement conventions rather than carrying specifications, so its legend and
  notes are reproduced as text instead.

Because the text layer is real, these tables are **parsed rather than transcribed** — the
first in this repository where that was possible. What the text layer will not do is decode:
the Type 1 fonts are MacRoman and every extractor hands back raw code points, and every Greek
letter comes from the Symbol font, where `m` is µ. That is the difference between the
**400 µA** of the output high voltage test condition and the **3.2 mA** of the output low
voltage one, which a layout-preserving extraction renders identically as `mA`. The tables are
therefore read out of `mutool`'s character stream, which carries the font and size of every
glyph, and checked against poppler — which loses the distinction in exactly the places the
generator claims to have found it.

That reading turned up several ways in which this digitisation is not what it says it is.
**All eleven pages of Section 11 carry a different manual's running footer** — `MC68838
USER'S MANUAL`, folios 13-1 to 13-11. The acronym list is bound out of order, printed page v
sitting after page xix. The note under Figure 10-2 misprints the 0.8 V threshold as **.08 V**,
spells *otherwise* as **othervise**, and then physically breaks up, dropping "will be linear"
altogether. And the AC table names the acknowledge signals collectively as **`DSACK≈`** — the
Symbol font's *approximately equal* — ten times, defining it nowhere, where the other 454
occurrences in the manual write `DSACK0` and `DSACK1` out in full.

### [`MC68040UM_split/`](MC68040UM_split/README.md) — M68040 User's Manual

The 442-page manual for the MC68040 and its four variants — the MC68LC040 (no FPU), the
MC68EC040 (no FPU, no MMU) and the 3.3 V MC68040V and MC68EC040V — as **22 PDFs**. Like the
MC68020 manual it has a real text layer and an outline of its own; its 333 bookmarks are
carried through and verified, and 237 figure and table captions added. The concatenated
text of the parts is byte-for-byte the whole manual's.

Also here:

- **[`ac-electrical-specifications.csv`](MC68040UM_split/ac-electrical-specifications.csv)**
  — the clock, output and input AC timing of **all four device sections** (§11 and
  Appendices A, B and C), 852 limits, long-form because the parts are graded differently and
  only the MC68040 distinguishes large- and small-buffer outputs; with the notes, DC tables,
  maximum ratings, power dissipation, and the worked thermal examples of §11.9 in four more
  CSVs.
- **Six timing figures** — Figures 11-1 and 11-3 to 11-7 as scalable SVG, each with a page
  carrying all four parts' limits beside it, since the manual draws each figure once per
  device with the same callouts. Figure 11-2 and Appendix C's four LPSTOP figures get
  pages of their legend or specifications instead of a redrawing.
- **[`pin-assignments.md`](MC68040UM_split/pin-assignments.md)** — the seven
  pin-assignment drawings of §12.2 (four pin grid arrays, three 184-pin quad flat packs)
  as one table by signal, with CSV, read from the text layer and checked against the
  boundary-scan pin map of §6 and the power-pin tables. It finds the S6 ground-pin fault
  of the addendum repeated on the quad flat packs' pin 10, and the MC68040V quad flat
  pack drawing three V<sub>CC</sub> pins its grid array keeps as ground.
- **The published errata** — Motorola's 1998 addendum and its documentation clarification,
  37 items, attached to the part PDFs as margin comments beside the passages they concern
  and listed by section in the directory's README. Comparing them with the manual shows the
  addendum naming the wrong page for one PGA pin correction, the two documents disagreeing
  on which write-back slot a known fault duplicates, and eight items already present in
  this revision of the manual.

Every AC, DC and power value is corroborated by a second, independent reading of the page,
and every thermal example is recomputed from the manual's own equations. That found **the
leakage-current limits printed without their minus signs**, the MC68EC040's leakage limits
printed in **milliamps rather than microamps**, an output note naming the wrong
specifications, and **eight arithmetic errors in the thermal tables** — including a block of
Table 11-3 whose rows carry each other's results, and one carrying the results for a 9.4 W
row the table does not have.

### [`MC68060UM_split/`](MC68060UM_split/README.md) — M68060 User's Manual

The 416-page manual for the MC68060, MC68LC060 (no FPU) and MC68EC060 (no FPU, no MMU) as
**23 PDFs**, with its 303 bookmarks carried through and verified and 242 figure and table
captions added. Motorola's **errata sheet** (Rev 4.0, October 1996, 37 items with the mask
sets each applies to) and the **1998 addendum** to the manual are not just listed but
applied: every item is attached to the part PDFs as a margin comment and listed by section,
and every derived file reflects them.

Also here:

- **[`ac-electrical-specifications.csv`](MC68060UM_split/ac-electrical-specifications.csv)**
  — Section 12's clock, output and input AC timing at 50, 66 and 75 MHz, both pad columns
  of the output table, with each limit **as printed and as corrected**, and the erratum and
  mask sets behind every correction; with the notes, DC tables and power dissipation in
  three more CSVs, and every correction and its outcome — applied, already printed,
  superseded or added — in `errata-corrections.csv`.
- **Eight timing figures** — Figures 12-1 to 12-8 as scalable SVG, their edges taken from
  the page's vector paths, each with a page carrying its limits, corrected values in bold
  and linked to their errata.
- **[`pin-assignments.md`](MC68060UM_split/pin-assignments.md)** — all four packages side by
  side: the manual's pin grid array and 208-pin quad flat pack, the latter **withdrawn** by
  the addendum, and the 240-pin quad flat pack and 304-ball TBGA that replaced it for the
  MC68LC060 and MC68EC060, from three separate Motorola sheets. Checked against the
  boundary-scan pin map, the power tables, the TBGA's case outline and each other, it finds
  the 208-pin power table listing one pin twice and two not at all.

Every AC, DC and power value is corroborated by a second, independent reading of the page,
and every correction by the words of its erratum. The comparison found **several spec
changes already printed** in this edition's later Section 12, one (S5) superseded by a lower
printed value, a workaround that sets a bit the manual calls reserved, and the boundary-scan
description numbering its register the other way from the manual's table.

### [`MC68851UM_split/`](MC68851UM_split/README.md) — MC68851 PMMU User's Manual

The 356-page manual for the MC68851 paged memory management unit, the MC68020's
external MMU, as **23 PDFs**. It is a paper scan with an OCR text layer and no outline, so
all **607 bookmarks** are rebuilt: 376 paragraph headings from the contents, each verified
on its body page against folios read back from the running footers; 196 figure and table
captions; and the twelve instruction descriptions of Appendix A. The nine Section 12 timing
diagrams are bound on foldout sheets after Appendix C and get a part of their own.

Also here:

- **[`ac-electrical-specifications.csv`](MC68851UM_split/ac-electrical-specifications.csv)**
  — the clock and bus AC tables, 126 rows at 12.5, 16.67 and 20 MHz, with the Mode
  column and every note marker; with the notes, Table 12-1 (the manual's own index of the
  specifications by signal) and the DC and thermal tables in three more CSVs.
- **Ten timing figures** — Figures 12-2 to 12-11 as scalable SVG, measured off the
  foldouts and drawn with the source's three line weights (MC68851, main processor,
  external device), each with a page carrying the limits of every specification marked on
  it.
- **[`pin-assignments.md`](MC68851UM_split/pin-assignments.md)** — the 132-pin PGA by
  signal and as a grid, checked against Table 3-2 and both power-pin tables.

The values are transcribed from the page images and checked five ways: against the OCR,
against Table 12-1, for internal consistency, for notes and modes, and against the callouts
on the figures. Every disagreement is explained. Table 12-1 cites a **specification 19 that
does not exist** and files four others under the wrong signal. The RC20 column prints two
maxima of 0 against non-zero minima. Figure 12-7 carries a callout, **47C**, that no table
defines. The figures and the Figure Ref. column disagree in three places. And every page of
the contents and lists is footed **"MC68030 USER'S MANUAL"**. No errata sheet for the
MC68851 was available.

## Source documents

These are third-party copyrighted manuals and are **not tracked here** — `.gitignore`
excludes every PDF in the repository root permanently, and the one text file named below. To reproduce or verify any of the
derived material, place your own copies in the repository root and check them against:

| File name | Size (bytes) | SHA-256 |
|---|--:|---|
| `MC68030UM.pdf` | 22,470,628 | `07a676828a5e476b96f24a8b963fd06b79b5860dac35166a182205ecbb9c7f95` |
| `M68000PRM.pdf` | 4,725,896 | `06e4864b78da0e815054cead9326b7ec9914661f240fd39a455f2061ff47c4e8` |
| `MC68030EC.pdf` | 574,322 | `d0de2af8cb4e806bc1d2f776baf1adb42174243167dcf9a6ed64d53cd812084e` |
| `MC68881UM.pdf` | 9,440,147 | `bb8cbc5262212a431ecb56fd4e5ba6334ecdc5f5ff996bedd729180c91700f2c` |
| `MC68000UM.pdf` | 11,152,468 | `e41cbe7e14dc7cb853f1185adb1dcd7043d2a2a3f43cdc909e0f6c146007a8e5` |
| `MC68020UM.pdf` | 3,154,395 | `fbe70a64cd3c15141d2d351b992bc58247875975325714cd53c0dc6f2ebfdea8` |
| `MC68040UM.pdf` | 5,038,397 | `aed5a038586dd2f610068efa01919fc552dc65bfd1a9274a333bad29dbd48894` |
| `MC68040-User-Manual-Errata.pdf` | 83,697 | `9e1964382f1593a98fb468e71a345f8b2256d7510c85036385a77392e5099a29` |
| `MC68040DE_D.txt` | 5,697 | `9d2a87ba2c2259253caedff639de63830c51ad9410340868b3060fd5bf9fd987` |
| `MC68060UM.pdf` | 2,963,802 | `313fd672dfac8f1d1bb580ad61e8e1583a38b07fb4e2891aff7f29ef49d3ef40` |
| `MC68060UMAD.pdf` | 194,008 | `7d43c762f49a3ad3b0856e7425432c44ebd199de0ae619d1b3342429ba91b91a` |
| `MC68060DE.pdf` | 87,591 | `8d396ab5ef7757dfeec84b61ed7ad96e92a1339da59949be6bb90257961f046f` |
| `MC68060PP2.pdf` | 12,787 | `bf1cf0bf4d733193d97a40eb543ac8841dd2e8cc72456fbb5bd42c75af8a732f` |
| `MC68060ZUPOD.pdf` | 31,222 | `8c595497d5ef5562ad96bdd7330dd25e031d514d3c6fb07c4fcb3d58118a078d` |
| `MC68060CO.pdf` | 78,123 | `c5d9fdaf1bb56b4b203b06946693fe3aa16d6f674a32fc762b88e02985aa45cd` |
| `MC68851_PMMU_Users_Manual_3ed_1988.pdf` | 14,980,771 | `6e4bd09edf761bd7325a1fdc75709cc93c9f666829f3b6235ffb0cb1c00a5139` |

```sh
sha256sum -c <<'EOF'
07a676828a5e476b96f24a8b963fd06b79b5860dac35166a182205ecbb9c7f95  MC68030UM.pdf
06e4864b78da0e815054cead9326b7ec9914661f240fd39a455f2061ff47c4e8  M68000PRM.pdf
d0de2af8cb4e806bc1d2f776baf1adb42174243167dcf9a6ed64d53cd812084e  MC68030EC.pdf
bb8cbc5262212a431ecb56fd4e5ba6334ecdc5f5ff996bedd729180c91700f2c  MC68881UM.pdf
e41cbe7e14dc7cb853f1185adb1dcd7043d2a2a3f43cdc909e0f6c146007a8e5  MC68000UM.pdf
fbe70a64cd3c15141d2d351b992bc58247875975325714cd53c0dc6f2ebfdea8  MC68020UM.pdf
aed5a038586dd2f610068efa01919fc552dc65bfd1a9274a333bad29dbd48894  MC68040UM.pdf
9e1964382f1593a98fb468e71a345f8b2256d7510c85036385a77392e5099a29  MC68040-User-Manual-Errata.pdf
9d2a87ba2c2259253caedff639de63830c51ad9410340868b3060fd5bf9fd987  MC68040DE_D.txt
313fd672dfac8f1d1bb580ad61e8e1583a38b07fb4e2891aff7f29ef49d3ef40  MC68060UM.pdf
7d43c762f49a3ad3b0856e7425432c44ebd199de0ae619d1b3342429ba91b91a  MC68060UMAD.pdf
8d396ab5ef7757dfeec84b61ed7ad96e92a1339da59949be6bb90257961f046f  MC68060DE.pdf
bf1cf0bf4d733193d97a40eb543ac8841dd2e8cc72456fbb5bd42c75af8a732f  MC68060PP2.pdf
8c595497d5ef5562ad96bdd7330dd25e031d514d3c6fb07c4fcb3d58118a078d  MC68060ZUPOD.pdf
c5d9fdaf1bb56b4b203b06946693fe3aa16d6f674a32fc762b88e02985aa45cd  MC68060CO.pdf
6e4bd09edf761bd7325a1fdc75709cc93c9f666829f3b6235ffb0cb1c00a5139  MC68851_PMMU_Users_Manual_3ed_1988.pdf
EOF
```

Editions, for identification:

| File | Document | Edition | Pages |
|---|---|---|--:|
| `MC68030UM.pdf` | MC68030 Enhanced 32-Bit Microprocessor User's Manual | `MC68030UM/AD` Rev. 2, © 1990 Motorola, published by Prentice-Hall | 599 |
| `M68000PRM.pdf` | M68000 Family Programmer's Reference Manual (Includes CPU32 Instructions) | © 1992 Motorola; owner-password encrypted (RC4) | 646 |
| `MC68030EC.pdf` | MC68030 Electrical Specifications | `MC68030EC/D` Rev. 1, © 1990 Motorola | 19 |
| `MC68881UM.pdf` | MC68881/MC68882 Floating-Point Coprocessor User's Manual | Second Edition, © 1989 Motorola, published by Prentice-Hall; reprinted 12/93 | 409 |
| `MC68000UM.pdf` | M68000 8-/16-/32-Bit Microprocessors User's Manual | `M68000UM/AD` Rev. 5, Ninth Edition, © 1993 Motorola; printed 10/93 | 216 |
| `MC68020UM.pdf` | MC68020/MC68EC020 Microprocessors User's Manual | First Edition, © 1992 Motorola; reprinted by Freescale, distilled 9/95 | 306 |
| `MC68040UM.pdf` | M68040 User's Manual | `M68040UM/AD`, © 1990 Motorola, revised 1992 and 1993; reprinted by Freescale, appendices A and B stamped REV2.3, 1/2000 | 442 |
| `MC68040-User-Manual-Errata.pdf` | Addendum to MC68040 User Manual | `MC68040UMAD/AD`, June 22, 1998 | 5 |
| `MC68040DE_D.txt` | Documentation Clarification for MC68040 (2E42K mask set), MC68EC040 & MC68LC040 (2E71M mask set) | undated, plain text, Rev. A change history | — |
| `MC68060UM.pdf` | M68060 User's Manual, Including the MC68060, MC68LC060, and MC68EC060 | `M68060UM/AD`, © 1994 Motorola; Section 12 a later replacement stamped PRELIMINARY; NXP logo on every page; owner-password encrypted (RC4) | 416 |
| `MC68060UMAD.pdf` | Addendum to MC68060 User Manual | `MC68060UMAD/AD`, 25 March 1998, Revision 0.1 | 2 |
| `MC68060DE.pdf` | 68060 Errata | Rev 4.0, 10/18/96 | 12 |
| `MC68060PP2.pdf` | MC68060 240 PIN CQFP (TOP VIEW) | undated pinout drawing | 1 |
| `MC68060ZUPOD.pdf` | TBGA 304 BALL DEFINITION | Rev D, 12/7/98, marked "Motorola Confidential" | 1 |
| `MC68060CO.pdf` | TBGA case outline | Case 1137B-01, Issue O, 07/24/97 | 1 |
| `MC68851_PMMU_Users_Manual_3ed_1988.pdf` | MC68851 Paged Memory Management Unit User's Manual | `M68851UM/AD` Rev. 2; cover "Third Edition", title page "Second Edition"; © 1989, 1988 Motorola, published by Prentice Hall; printed 4/93; scan with OCR text layer | 356 |

A checksum mismatch does not necessarily mean the wrong manual — these scans circulate in
several distinct digitisations. It does mean page numbers and bookmark offsets in the split
indexes may not line up with your copy, since every page range recorded here was derived
from the file above.

## How it was made

Splitting used `pdftk` throughout: dump the bookmarks, derive section boundaries, confirm
each boundary against the page text, `pdftk cat` the range, then reinject the sub-bookmarks
remapped to the new page numbering. Where a manual has no usable outline of its own, the
sub-bookmarks are reconstructed — from running headers, or from the manual's own table of
contents — and every reconstructed entry is verified against the page it points at before
it is kept. Every split was verified afterwards for page-count
conservation, readability under `mutool`, and the absence of the blank placeholder bookmarks
`pdftk` inserts when an outline skips a level.

Each subdirectory's `README.md` documents its own contents, method and caveats.
