# M68040 User's Manual — split by section

`MC68040UM.pdf` is Motorola's M68040 user's manual (M68040UM/AD, © 1990, revised 1992
and 1993, reprinted by Freescale), 442 pages covering five parts: the MC68040, the
MC68LC040 (no floating-point unit), the MC68EC040 (no floating-point unit and no MMU), and
the 3.3 V MC68040V and MC68EC040V. Like the MC68020 manual it has a real text layer and an
outline of its own.

This directory holds the same 442 pages cut into 22 PDFs, with the outline carried through
and every figure and table caption added; the electrical specifications of all four
device sections as CSV, checked against an independent reading; the six AC timing figures
redrawn as SVG, each with a page carrying every part's limits beside it; the worked
thermal examples of §11.9, with their arithmetic redone; and Motorola's published errata,
attached to the parts as comments and [listed by section](#published-errata-and-clarifications).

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

## The pin assignments

[`pin-assignments.md`](pin-assignments.md) puts the seven pin-assignment drawings of
§12.2 side by side — four pin grid arrays and three 184-pin quad flat packs, nine columns
once the MC68EC040V is separated from the MC68040V drawing it shares — with one row per
signal and the pin carrying it in each package, and marks the active-low signals. The
data is in [`pin-assignments.csv`](pin-assignments.csv) and
[`pin-assignment-packages.csv`](pin-assignment-packages.csv).

The drawings are read from the text layer, not by eye, and checked four ways: against
§6's boundary-scan pin map, which agrees on all 179 MC68040 pins; against the power-pin
table under each drawing; against the differences between the parts that §1 and the
appendices describe; and each part's two packages against each other. That confirms the
addendum's S6 correction — with page 12-4 in place of its 12-5 — and finds the same fault
on pin 10 in the quad flat pack tables of pages 12-6 and 12-7. The MC68040V quad flat
pack also moves three ground pins to V<sub>CC</sub>, a change its grid array does not
make, and both V drawings leave unconnected the `JS0` pin Appendix C lists. Details are
[in the document](pin-assignments.md#what-the-drawings-show).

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

## Published errata and clarifications

Motorola published two documents correcting this manual, neither of them in this
repository:

| File | What it is | Bytes | SHA-256 |
|---|---|--:|---|
| `MC68040-User-Manual-Errata.pdf` | *Addendum to MC68040 User Manual*, MC68040UMAD/AD, June 22, 1998: five titled corrections and twenty "General Operation" clarifications | 83,697 | `9e1964382f1593a98fb468e71a345f8b2256d7510c85036385a77392e5099a29` |
| `MC68040DE_D.txt` | *Documentation Clarification* for the MC68040 2E42K and the MC68EC040/MC68LC040 2E71M mask sets, undated: twelve items | 5,697 | `9d2a87ba2c2259253caedff639de63830c51ad9410340868b3060fd5bf9fd987` |

Each item is attached to the part PDFs as a comment (a sticky note in the left margin,
beside the heading, caption or line it concerns), carrying the item's text verbatim and,
where there is one, the remark given below. They are listed here by the section they
concern; an item concerning several sections is listed in each. Eleven of the twelve
clarification items restate addendum items and are given with them; the twelfth, on
MOVE16 with Ax = Ay, is already in the manual.

What the comparison found:

* **The addendum names the wrong page for one PGA correction.** It says the tables on pages
  12-2, 12-3 and 12-5 list S6 as Internal Logic GND. Pages 12-2 and 12-3 do; page 12-5
  does not — but page 12-4, the MC68EC040, does, and its drawing shows JS1 at S6.
  The quad flat pack tables on pages 12-6 and 12-7 make the same mistake with pin 10,
  which the addendum does not mention ([pin assignments](pin-assignments.md)).
* **It calls §7.8.2 "Section 8.2"** when saying the bus arbitration examples on pages 7-52
  to 7-58 contain errors.
* **The two documents disagree on the duplicated write-back.** The clarification's item 11
  says WB1 and **WB3**; the addendum's item 17 says WB1 and **WB2**, and its pseudo-code
  compares WB1 with WB2.
* **The FE package's θJC fills a gap the manual leaves open.** The 184-pin QFP is sold
  only as the MC68LC040, MC68EC040 and MC68040V, and Appendices A and B give θJC for the
  PGA alone; Appendix C prints it as TBD.
* **Several items are already in this revision of the manual**, which is later than some
  of them: Table 1-4's note 7 (MOVE16 with Ax = Ay), §5.6.1's "disregard request
  condition", §7.4.5's LOCK during a line push, §7.8.1's BG negation between tenures, §4.3.3's
  locked access hitting a disabled cache, §8.4's S bit on an address error during RTE,
  §5.3.3's TLN pins during instruction fills, and §3.2.1's incoherent descriptors.
* **None of them touches the defects listed in the next section.**

The clarification's change history cites items #I1–#I5, #H1, #E2–#E4, #G2 and #F1–#F6,
which it does not list.

<!-- make-errata.py: begin -->

### [Sec. 1 — Introduction](04-section-01-introduction.pdf)

* **p. 1-20 — MOVE16 (Ax)+,(Ay)+ with Ax = Ay increments once.** Clarification item 5.

  > MOVE16 (Ax)+,(Ay)+ where Ax=Ay is functionally the same as MOVE16 (Ax),(Ay)+. The address register only gets incremented once and the line is copied over itself instead of copied into the next line.

  Already Table 1-4's note 7, nearly word for word. The addendum has no item of its own for it, but its item 6 depends on it.

### [Sec. 2 — Integer Unit](05-section-02-integer-unit.pdf)

* **p. 2-8 — A locked access can hit in a disabled data cache.** Addendum, General Operation item 5 = Clarification item 1.

  > A locked access can erroneously hit in the data cache, even though the data cache is disabled. When the data cache is re-enabled at a later time, the first non-locked access that misses in the data cache will not be allocated in the data cache. Although it is unclear what impact this has on typical systems, to avoid encountering this item, it is best to invalidate the data cache when it is disabled.

  > If a locked access hits in the data cache, but the data cache is disabled, when the data cache is re-enabled, the next non-locked access that misses in the data cache will not be cached. This problem can be avoided by invalidating the data cache when it has been disabled.

### [Sec. 3 — Memory Management Unit](06-section-03-memory-management-unit.pdf)

* **p. 3-4 — The TCR P bit is undefined after reset.** Addendum, General Operation item 14.

  > The P bit of the TC is undefined out of reset. This bit must be set properly to the desired page size before enabling the MMU.

* **p. 3-12 — No descriptors in copyback pages, no U=0 M=1 descriptors.** Addendum, General Operation item 13.

  > Table and page descriptors must not be placed in cacheable copyback pages. Also, the operating system must not leave page descriptors in pathological combinations such as U=0, M=1. This error condition may cause silent data corruption.

  This paragraph already forbids U=0, M=1 with PDT 01 or 11, and warns about copyback tables for a MOVE16 table search; the addendum widens both to every table and page descriptor.

* **p. 3-13 — MOVE16 write ATC fault invalidates a dirty line.** Addendum, General Operation item 18 = Clarification item 12.

  > Under certain circumstances, a MOVE16 write ATC fault improperly invalidates a dirty cache line. The following steps are needed to encounter this item: 1) Assume a physical cache line at address $xxxxxZZZ that is in the data cache and is marked dirty. 2) Execute MOVE16 src,$yyyyyZZZ, where the page descriptor for logical page $yyyyy is marked invalid, but the physical address field in this invalid descriptor (supposed to be undefined) is $xxxxx. 3) The MOVE16 write access results, as it should, in an access error exception since the page descriptor for the MOVE16 write destination is an invalid descriptor. However, the physical address field in the invalid descriptor is incorrectly used as a valid translation of logical page $yyyyy, and the "matching" cache line $xxxxxZZZ is incorrectly invalidated, causing a loss of data. A workaround is to set the physical address field in all invalid descriptors to a physical page which is never mapped in the system. A MOVE16 write fault will never find a matching line in the cache to (incorrectly) invalidate.

  > (MC68040 & MC68LC040 only) MOVE16 write accesses to a memory page marked invalid may improperly invalidate a dirty cache line. To avoid this case set the physical address field in all invalid MMU descriptors to a physical page which is NEVER mapped in the system. A MOVE16 write fault will never find a matching line in the cache to (incorrectly) invalidate.

### [Sec. 4 — Instruction and Data Caches](07-section-04-instruction-and-data-caches.pdf)

* **p. 4-7 — A locked access can hit in a disabled data cache.** Addendum, General Operation item 5 = Clarification item 1.

  > A locked access can erroneously hit in the data cache, even though the data cache is disabled. When the data cache is re-enabled at a later time, the first non-locked access that misses in the data cache will not be allocated in the data cache. Although it is unclear what impact this has on typical systems, to avoid encountering this item, it is best to invalidate the data cache when it is disabled.

  > If a locked access hits in the data cache, but the data cache is disabled, when the data cache is re-enabled, the next non-locked access that misses in the data cache will not be cached. This problem can be avoided by invalidating the data cache when it has been disabled.

  Already stated here; the clarifications add the remedy, invalidating the data cache when it is disabled.

* **p. 4-7 — MOVE16 write-protect fault with Ax = Ay loses a dirty line.** Addendum, General Operation item 6 = Clarification item 4.

  > When a TLB or TTR write protect fault is taken on the MOVE16 write, in which the MOVE16 source is dirty in the cache, and that the source and destination addresses for the MOVE16 are the same, (specifically, a MOVE16 (Ax)+,(Ay)+ instruction in which Ax=Ay), the associated dirty cache line is invalidated and lost.

  > If a MOVE16 instruction has both source & destination addresses hitting in the same copyback mode cache line (effectively a cache line push), the source is dirty in the cache line, and the access is write- protected, then the dirty cached data may be lost.

* **p. 4-9 — Misaligned reads of shared memory and snoop invalidation.** Addendum, General Operation item 9 = Clarification item 9.

  > A misaligned data cache lookup with Snoop Invalidate may result in wrong data. The following sequence describes this problem: 1) The 040 performs a misaligned read that spans two cache lines, and the first part of a misaligned data read hits in the first cache line, and the data is used. 2) A snoop occurs on the second cache line associated with the second part of the misaligned read, hence invalidating the second cache line and updating main memory with new data. 3) The second part of the misaligned read misses in the data cache, goes out to main memory and picks up the new data. Hence, the operand read by the 040 is half old, half new. In this case, the correct data is dependent on the timing of the read relative to the snoop access. The correct answer needs to be the "old" data in its entirety, or the "new" data in its entirety, not the half-new, half-old as supplied by the processor in this case. There are two possible workarounds: 1) Shared memory space must be accessed using aligned operand accesses only 2) Shared memory pages must be accessible to only one master at any one time (implemented via semaphores, and these semaphores must not be misaligned).

  > Bus Snooping operation requires that accesses to shared memory space by either the 68040 or an alternate master must be aligned (i.e. misaligned data cache reads into a shared memory space may result in operands corrupted by intervening snoop cycles). When shared memory accesses are controlled via a software semaphore technique, the semaphore locations should not be misaligned in memory.

### [Sec. 5 — Signal Description](08-section-05-signal-description.pdf)

* **p. 5-6 — TLN1–TLN0 are not valid during instruction line fetches.** Addendum, General Operation item 1.

  > During instruction line fetches, theTLN pins are not valid. However, they are valid for data line fetches.

  Already stated: this paragraph makes the TLNx signals undefined for other accesses to instruction space, and its continuation on the next page (5-7) says the TLNx pins do not indicate the correct TLN number when an instruction cache burst fill occurs.

* **p. 5-7 — LOCK is asserted during the line push of a locked access.** Addendum, General Operation item 7 = Clarification item 3.

  > If a LOCKED access (TAS/CAS instruction) hits a dirty entry in the data cache, it invalidates the matching valid entry and pushes it out. The 040 will begin asserting the external LOCK\* pin on this cache push. Strictly speaking, the proper behavior of the 040 should be to perform the cache line push first before asserting the LOCK\* signal. A workaround for systems that cannot tolerate long periods of time in which the LOCK\* is asserted, is to place semaphores in cache-inhibited space to avoid this situation.

  > If a locked access (TAS/CAS instruction) references a dirty entry in the data cache, it invalidates the proper cache entry and pushes this data onto the data bus. However, the 68040 asserts the LOCK\* signal during the bus cycle for the push and keeps the signal asserted until the completion of the locked access. Therefore, to avoid this case for systems where these instructions are used for control of semaphores, have the semaphores located in cache-inhibited space.

* **p. 5-9 — TA asserted with TS during burst-inhibited transfers.** Addendum, General Operation item 11 = Clarification item 8.

  > If a line transfer is burst inhibited via the assertion of TBI\*, three additional longword bus cycles are run by the 040 to complete the original line transfer. Within the tenure of these fake-burst transfers, assertion of TA\* during the BCLK edges in which TS\* s asserted will result in improper sequencing of the line transfer. Normally, the 040 ignores TA\* during these edges. The workaround is to ensure that TA\* is negated whenever TS\* is asserted.

  > If a line transfer is burst inhibited by asserting the TBI\* signal, three additional longword bus cycles are run by the 68040 to complete the original line transfer. Within the tenure of these fake-burst transfers, assertion of TA\* during the BCLK cycles in which TS\* is asserted will result in improper sequencing of the burst inhibited line transfer. In all other cases the 68040 ignores the TA\* input signal when the TS\* output is asserted.

* **p. 5-10 — BR may be asserted and negated with no bus cycle.** Addendum, General Operation item 3.

  > Under certain conditions, the processor asserts BR\* and negates it later without executing a bus cycle. External arbiter designs take into account this possible behavior.

  Already stated here, as the "disregard request condition".

* **p. 5-10 — One BCLK edge with every BG negated between bus tenures.** Addendum, General Operation item 4 = Clarification item 2.

  > In a two, '040-type master system when a master which implicitly owned the bus has its BG\* negated it tristates the address and attribute lines it was driving in the next clock period. However, if another '040-type master is given the bus with its BG\* asserted at the same time the previous master has its BG\* negated, this master can start driving its address and attribute lines at the same time the previous master is trying to tristate them. External arbiters must be designed such that there is at least one rising BCLK edge in which all bus masters have their respective BG\* inputs negated when transferring bus ownership to another master.

  > To avoid the possibility of momentary bus contention of address and attribute lines, a bus arbiter must insure that there is at least one clock after the 68040's BG\* is negated and before the new master's BG\* is asserted.

* **p. 5-12 — RESET signals exception stacking on PST3–PST0.** Addendum, General Operation item 2.

  > The RESET instruction causes the PSTx signals to indicate exception stacking instead of START/ CONTINUE encoding.

### [Sec. 7 — Bus Operation](10-section-07-bus-operation.pdf)

* **p. 7-26 — LOCK is asserted during the line push of a locked access.** Addendum, General Operation item 7 = Clarification item 3.

  > If a LOCKED access (TAS/CAS instruction) hits a dirty entry in the data cache, it invalidates the matching valid entry and pushes it out. The 040 will begin asserting the external LOCK\* pin on this cache push. Strictly speaking, the proper behavior of the 040 should be to perform the cache line push first before asserting the LOCK\* signal. A workaround for systems that cannot tolerate long periods of time in which the LOCK\* is asserted, is to place semaphores in cache-inhibited space to avoid this situation.

  > If a locked access (TAS/CAS instruction) references a dirty entry in the data cache, it invalidates the proper cache entry and pushes this data onto the data bus. However, the 68040 asserts the LOCK\* signal during the bus cycle for the push and keeps the signal asserted until the completion of the locked access. Therefore, to avoid this case for systems where these instructions are used for control of semaphores, have the semaphores located in cache-inhibited space.

  Already stated here: "LOCK may assert during the line push bus cycle".

* **p. 7-44 — BR may be asserted and negated with no bus cycle.** Addendum, General Operation item 3.

  > Under certain conditions, the processor asserts BR\* and negates it later without executing a bus cycle. External arbiter designs take into account this possible behavior.

* **pp. 7-44, 7-48 — One BCLK edge with every BG negated between bus tenures.** Addendum, General Operation item 4 = Clarification item 2.

  > In a two, '040-type master system when a master which implicitly owned the bus has its BG\* negated it tristates the address and attribute lines it was driving in the next clock period. However, if another '040-type master is given the bus with its BG\* asserted at the same time the previous master has its BG\* negated, this master can start driving its address and attribute lines at the same time the previous master is trying to tristate them. External arbiters must be designed such that there is at least one rising BCLK edge in which all bus masters have their respective BG\* inputs negated when transferring bus ownership to another master.

  > To avoid the possibility of momentary bus contention of address and attribute lines, a bus arbiter must insure that there is at least one clock after the 68040's BG\* is negated and before the new master's BG\* is asserted.

  *p. 7-48:* Already required here, in §7.8.1, with "nagated" for "negated".

* **p. 7-47 — Figure 7-30: Implicit Ownership to OWN/PARK needs BG and IBR.** Addendum, “State Machine Transition”.

  > Page 7-47 Figure 7-30: State machine should indicate that a transistion from the Implicit Ownership state to the OWN/PARK state be caused by the condition: BG (bus grant) asserted and IBR (internal bus request) asserted.

* **p. 7-52 — The bus arbitration examples contain errors.** Addendum, “Erroneous Bus Arbitration Examples”.

  > Page 7-52 to 7-58: Section 8.2 Bus Arbitration Examples section contains many errors in various figures. Please ignore this section if it confuses the reader.

  The addendum calls this "Section 8.2"; pages 7-52 to 7-58 hold §7.8.2 Bus Arbitration Examples, and §8.2 is Exception Types.

* **p. 7-59 — Misaligned reads of shared memory and snoop invalidation.** Addendum, General Operation item 9 = Clarification item 9.

  > A misaligned data cache lookup with Snoop Invalidate may result in wrong data. The following sequence describes this problem: 1) The 040 performs a misaligned read that spans two cache lines, and the first part of a misaligned data read hits in the first cache line, and the data is used. 2) A snoop occurs on the second cache line associated with the second part of the misaligned read, hence invalidating the second cache line and updating main memory with new data. 3) The second part of the misaligned read misses in the data cache, goes out to main memory and picks up the new data. Hence, the operand read by the 040 is half old, half new. In this case, the correct data is dependent on the timing of the read relative to the snoop access. The correct answer needs to be the "old" data in its entirety, or the "new" data in its entirety, not the half-new, half-old as supplied by the processor in this case. There are two possible workarounds: 1) Shared memory space must be accessed using aligned operand accesses only 2) Shared memory pages must be accessible to only one master at any one time (implemented via semaphores, and these semaphores must not be misaligned).

  > Bus Snooping operation requires that accesses to shared memory space by either the 68040 or an alternate master must be aligned (i.e. misaligned data cache reads into a shared memory space may result in operands corrupted by intervening snoop cycles). When shared memory accesses are controlled via a software semaphore technique, the semaphore locations should not be misaligned in memory.

### [Sec. 8 — Exception Processing](11-section-08-exception-processing.pdf)

* **pp. 8-6, 8-12 — TEA on a line push near an interrupt: spurious interrupt.** Addendum, General Operation item 8 = Clarification item 6.

  > Bus error (TEA\* asserted) on cache line push within the neighborhood of an interrupt exception processing sequence may cause a Spurious Interrupt Exception instead of an Access Error Exception.The following sequence describes the problem: 1) IPLx\* lines are asserted to signal an interrupt request. 2) IPEND\* is asserted to signal a pending interrupt processing. 3) A cache push of a data cache line occurs. This cache push to memory results in a physical bus error (TEA\* asserted). The PSTx=$F indicates exception stacking, although the 040 has not yet begun exception processing or exception stacking for the interrupt. 4) The 040 starts exception stacking for a Spurious Interrupt Exception. In the strictest definition of a Spurious Interrupt, there is only one case in which the Spurious Interrupt Exception is signaled: physical bus error during an Interrupt Acknowledge Cycle. In this case, a bus error terminates a cache line push access instead of an Interrupt Acknowledge cycle. However, a cache line push access should be rare, if ever, in a typical system environment. The fact that the cache line resided in the cache prior to its push indicates that the physical memory associated with that cache line had been coherent and accessible at the time of its allocation into the cache. The workaround is treat this case as a catastrophic, non-recoverable case and to point the Spurious Interrupt Exception handler to the appropriate catastrophic system error entry point.

  > A bus error on a cache line push (TEA\* asserted) which is initiated after the IPEND\* signal is asserted to signal pending interrupt processing may cause a Spurious Interrupt Exception instead of an Access Fault Exception. This is a non-recoverable bus error case which may be detected in the Spurious Interrupt Exception handler routine and dispatched to the appropriate system error routine.

  *p. 8-6:* The addendum calls the exception that should be taken "Access Error", the clarification "Access Fault"; the manual's name is Access Fault, its stack frame the access error stack frame.

* **p. 8-6 — TEA on the second line of a misaligned copyback write.** Addendum, General Operation item 10 = Clarification item 7.

  > If a write in copyback space is misaligned so that the operand request spans two cache lines, and a bus error (TEA\* asserted) is received on the fetch of the second, third or fourth longword of the second cache line fill, then the Access Error exception handling may not be recoverable without loss of data.Specifically, if subsequent instructions also write to an address that hits in the same first cache line used by the original instruction, then the data written by any number of these subsequent instructions may be lost, until an instruction misses in the cache or the fetch of the second line is terminated by a TEA\*. To recover from the bus errors (TEA\* asserted), 1) do not allow misaligned operands to span across two cache lines when using the copyback mode, or 2) place a NOP instruction after instructions which have misaligned write operands that span two cache lines in copyback space.

  > If a write in copyback space is misaligned so that the operand request spans two cache lines, and a bus error (TEA\* asserted) is asserted on the fetch of the second, third or fourth longword of the second cache line (i.e. addresses xxx4, xxx8 or xxxC), then the bus error may not be recoverable without loss of data. Specifically, if subsequent instructions also write to an address that overlaps the misaligned operand used by the original instruction, then the data written by any number of these subsequent instructions may be lost. For systems which wish to recover from physical bus errors of this type, insert a NOP instruction after the instruction which performs the original misaligned write.

* **pp. 8-8, 8-20 — Address error on RTE: the stacked SR has the S bit set.** Addendum, General Operation, unnumbered paragraph after item 3.

  > If in supervisor mode, a stack frame is restored which has an odd address PC and an SR which indicates user trace mode, then an address error is taken, but the SR stacked for the address error has the supervisor bit set in the SR. For the 030, the supervisor bit is clear.

  *p. 8-20:* Already stated here, in §8.4; where the addendum says "for the 030", this page says "for previous members of the M68000 family".

* **p. 8-9 — An exception-causing opcode at the end of a missing page.** Addendum, General Operation item 15 = Clarification item 10.

  > If the last 16 bits of a page is one of the special exception-causing change of flow cases: Illegal, Chk, A-Line, Unimplemented floating-point (type $2 stack frame), and the next page is non-existent (or nonresident, pdt=0), the exception is not reported immediately. Instead, the 040 attempts to prefetch the next instruction on the non-existent (or non-resident) page, resulting in an access fault exception in which the stacked program counter points to the special exception-causing change of flow instruction opcode, and the fault address points to the beginning of the non-existent (or non-resident) page. The workaround is to either avoid the above scenario, or to have the access error handler allocate the non-resident page, execute an RTE to effectively re-start the special exception-causing change of flow instruction.

  > (MC68040 & MC68LC040 only) If an A-line, Illegal, CHK, or Unimplemented Floating Point instruction is in the last 16 bits of a page and the next page does not exist (or is nonresident with pdt=0), the proper exception is not reported. Instead of reporting the proper exception, the 68040 attempts to prefetch the next instruction on the missing page, and an instruction ATC fault is reported with the fault address showing the first word of the missing page and the program counter showing the address of the instruction on the preceding page.

* **p. 8-25 — MOVES then MOVEM: CM bit wrongly set, interrupts held off.** Addendum, General Operation item 12.

  > Under limited instruction alignment and tablewalk-related conditions of a MOVES instruction execution resulting in an operand bus error, and the MOVES is immediately followed by a MOVEM instruction, the processor may improperly set the CM bit in the access error frame. When an RTE is eventually encountered to exit the access error handler and to restore this erroneous frame, and that the instruction to be restarted, as pointed to by the stacked program counter is not a MOVEM instruction, pending interrupts will not be reported until the next MOVEM instruction is encountered. The workaround is to place instructions between the MOVES-MOVEM instruction pair.

* **p. 8-26 — Tablewalk during stacking: WB1 duplicated in WB2.** Addendum, General Operation item 17 = Clarification item 11.

  > If a table walk occurs during exception stacking for a write access which was bus errored, the access error stack frame will incorrectly indicate valid WB1 and WB2 with the same address and data. To avoid a duplicate write, the access error handler must detect this case and discard the WB1 write-back. The pseudo-code is as follows: if (WB1V==1 && WB2V==1 && WB1S==WB2S && WB1A==WB2A){ WB1V=0; /\* clear WB1V, i.e. do not write-back WB1D\*/. }This workaround will not compromise data integrity, nor will it discard intentional multiple writes to serialized space.

  > (MC68040 & MC68LC040 only) If an MMU tablewalk occurs during exception stacking for a write access which was bus errored (TEA\* asserted), the access error stack frame will incorrectly indicate valid WB1 and WB3 with the same address and data. To recover from the bus error and avoid a duplicate write, the access error handler must detect this case and discard the WB1 write-back. Discarding the WB1 write-back in this way will not compromise data integrity, nor will it discard intentional multiple writes to serialized space.

  The two documents disagree: the clarification says WB1 and WB3, the addendum WB1 and WB2. The addendum's pseudo-code compares WB1 with WB2, so WB2 is meant.

* **p. 8-27 — I/O peripherals sensitive to double writes.** Addendum, General Operation item 16.

  > When accessing I/O peripherals that are sensitive to double writes, the following guidelines must be followed: 1) The peripheral must reside in non-cacheable, serialized memory. 2) If possible, use only instructions that can generate one data page fault per instruction. 3) Do not the use of the following instructions: bfclr, bfset, bfins, movem, fmove, fmovem, fsave, movep, movem.

  Quoted as printed, including "Do not the use of" and the list naming movem twice.

* **p. 8-31 — Table 8-6: "Write PD3-0 and skip" applies to one case only.** Addendum, “Access Error Stack Frame Combonations”.

  > Page 8-31 Table 8-6: In the column "Hard Cleanup Action", the comment "Write PD3-0 and skip" applies only to the the Write Page Fault case in which a MOVE16 (2M16=1)in the WB2S.

  Quoted as printed, including "the the" and "(2M16=1)in".

### [Sec. 9 — Floating-Point Unit](12-section-09-floating-point-unit.pdf)

* **pp. 9-6, 9-25 — BSUN handlers must use the stacked PC, not the FPIAR.** Addendum, General Operation item 19.

  > A floating point BSUN exception handler must use the PC in the integer stack frame to point to the offending floating point instruction. The value in the FPIAR is invalid.

  *p. 9-25:* Consistent with the next page (9-26), which says the M68040FPSP copies the stacked PC into the FPIAR before calling the user BSUN handler, for MC68881/MC68882 compatibility.

### [Sec. 11 — MC68040 Electrical and Thermal Characteristics](14-section-11-electrical-and-thermal-characteristics.pdf)

* **p. 11-1 — θJC of the 184-pin QFP (FE) package.** Addendum, “Theta Jc for FE (Ceramic Quad) package”.

  > Theta Jc for the FE package is the same as for the Pin Grid Array (RC) package: 3 Degrees Centigrade/Watt.

  This table gives θJC for the PGA package only. The FE suffix is the 184-pin QFP of §12.1, ordered only as MC68LC040, MC68EC040 and MC68040V, so the value matters to Appendices A, B and C rather than to this section.

### [Sec. 12 — Ordering Information and Mechanical Data](15-section-12-ordering-information-and-mechanical-data.pdf)

* **pp. 12-2, 12-3, 12-4, 12-5 — Pin S6 is MDIS, not Internal Logic GND.** Addendum, “PGA Drawing correction”.

  > Page 12-2, 12-3, 12-5: PGA drawing shows pin S6 correctly as MDIS\*. Table at bottom of page incorrectly lists pin S6 as Internal Logic GND.

  *p. 12-2:* Confirmed on this page: the drawing shows MDIS at S6, and the table lists S6 under Internal Logic GND.

  *p. 12-3:* Confirmed on this page: the drawing shows MDIS at S6, and the table lists S6 under Internal Logic GND.

  *p. 12-4:* The addendum names pages 12-2, 12-3 and 12-5, but the third page with the fault is this one, 12-4 (MC68EC040): its table lists S6 under Internal Logic GND while its drawing shows JS1 there, not MDIS - the MC68EC040 has no MMU to disable.

  *p. 12-5:* Named by the addendum, but this page is already correct: its table omits S6, and its drawing labels S6 MDIS\* ("On MC68EC040V this pin is called JS1"). The page with the fault is 12-4.

### [Appx. A — MC68LC040](16-appendix-a-mc68lc040.pdf)

* **p. A-7 — θJC of the 184-pin QFP (FE) package.** Addendum, “Theta Jc for FE (Ceramic Quad) package”.

  > Theta Jc for the FE package is the same as for the Pin Grid Array (RC) package: 3 Degrees Centigrade/Watt.

  The MC68LC040 is sold in the FE package (§12.1), but this table gives θJC for the PGA package only. The addendum supplies the missing value: 3 °C/W, the same.

### [Appx. B — MC68EC040](17-appendix-b-mc68ec040.pdf)

* **p. B-11 — θJC of the 184-pin QFP (FE) package.** Addendum, “Theta Jc for FE (Ceramic Quad) package”.

  > Theta Jc for the FE package is the same as for the Pin Grid Array (RC) package: 3 Degrees Centigrade/Watt.

  The MC68EC040 is sold in the FE package (§12.1), but this table gives θJC for the PGA package only. The addendum supplies the missing value: 3 °C/W, the same.

### [Appx. C — MC68040V and MC68EC040V](18-appendix-c-mc68040v-and-mc68ec040v.pdf)

* **p. C-19 — θJC of the 184-pin QFP (FE) package.** Addendum, “Theta Jc for FE (Ceramic Quad) package”.

  > Theta Jc for the FE package is the same as for the Pin Grid Array (RC) package: 3 Degrees Centigrade/Watt.

  Resolves this table's "TBD" for the surface-mount package: 3 °C/W, as for the PGA.

<!-- make-errata.py: end -->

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
python3 make-errata.py          # the published errata, as comments in the parts
python3 make-spec-csv.py        # the five CSVs
python3 check-spec-csv.py       # re-reads the PDF and checks them
python3 make-figure-svg.py      # Figures 11-3 to 11-7
python3 make-figure-pages.py    # the figure pages
python3 make-pin-assignments.py # the §12.2 pin assignments
```

`split-mc68040um.py` needs `pdftk` and `pdftotext`; the others need `mutool` and
`pdftotext`. All of them read `../MC68040UM.pdf`, which is not in this repository, except
`make-errata.py`, which reads the parts and the two errata documents,
`../MC68040-User-Manual-Errata.pdf` and `../MC68040DE_D.txt`. Splitting rebuilds the parts
without their comments; `split-mc68040um.py` runs `make-errata.py` afterwards when the
errata documents are present. Running `make-errata.py` again replaces its own comments and
reproduces the parts byte for byte.
