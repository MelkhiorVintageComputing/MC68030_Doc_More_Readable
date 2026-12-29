# Figure 12-3. MC68851 Initiated Read Cycle

MC68851 Paged Memory Management Unit User's Manual, Foldout-1 (PDF page 337 of `../MC68851_PMMU_Users_Manual_3ed_1988.pdf`; in this directory, part `21-timing-diagram-foldouts.pdf`).

![Figure 12-3](figure-12-03-mc68851-initiated-read-cycle.svg)

The horizontal axis is bus states: each grid line is a clock edge, rising at the start of the even states the source labels S0, S2 and S4. The line weights are the source's own key - heavy where the MC68851 drives a signal, medium for the main processor, light for an external device or alternate bus master - and a signal released to high impedance is drawn on the middle rail, light. Names are drawn without the overbars of the source; Table 3-2 gives which signals are active low. The source is schematic, nothing is to scale, so read the ordering and what each callout measures from the drawing, and the numbers from the table below. The edges were measured off a 300 dpi rendering of the scan against the clock row.

Both acknowledge rows are labelled DSACKx in the source: they are the first and the second of DSACK0 and DSACK1 to be asserted, and 31A, "DSACKx Asserted to DSACKx Valid (Assertion Skew)", is the time between them.

HALT is drawn at both levels after 60, the hold time for a retry: it may be negated or stay asserted from there.

12 and 12A share one dimension - PAS and DS negate together in a read - and are drawn as the source draws them, two discs on one arrow.

## Specifications marked on this figure

Each cell is *minimum / maximum*, as printed in §12.5 (clock input, printed page 12-3) and §12.6 (all bus operations, 12-4 to 12-8); an em dash is the manual's own "not specified". A letter in superscript is a note of the table, given in full below it; **Mode** is the table's own column (note b: T table walk, M mapping for a logical master - MS synchronous, MA asynchronous, MX either - O access to the MC68851's registers, X any). Every limit comes from [`ac-electrical-specifications.csv`](ac-electrical-specifications.csv).

| Spec | Characteristic | Mode | 12.5 MHz | 16.67 MHz | 20 MHz | Unit |
|---|---|---|--:|--:|--:|---|
| 6 | Clock High to FC, Size, RMC, Physical Address, Shared Address Valid (see Note a) | T<sup>b</sup> | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 8 | Clock High to FC, Size, RMC, Physical Address, Shared Address Invalid | T | 0 / — | 0 / — | 0 / — | ns |
| 9 | Clock Transition to PAS Asserted | T | 0 / 35 | 0 / 25 | 0 / 20 | ns |
| 9A<sup>k</sup> | PAS to DS Assertion (Read) (Skew) | T | -20 / 20 | -15 / 15 | -10 / 10 | ns |
| 11<sup>p</sup> | FC, Size, RMC, Physical Address, Shared Address Valid to PAS, DS Asserted | T | 20 / — | 15 / — | 10 / — | ns |
| 12 | Clock Low to PAS Negated | T | 0 / 35 | 0 / 25 | 0 / 20 | ns |
| 12A | Clock Low to DS Negated | T | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 13 | PAS, DS Negated to FC, Size, RMC, Physical Address, Shared Address Invalid (see Note u) | T | 20 / — | 15 / — | 10 / — | ns |
| 14 | PAS, DS (Read) Width Asserted | T | 120 / — | 100 / — | 85 / — | ns |
| 16 | Clock High to PAS, DS, R/W, DBDIS High Impedance | T | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 17 | PAS, DS Negated to R/W Invalid (Read or Write) | T | 20 / — | 15 / — | 10 / — | ns |
| 18 | Clock High to R/W High (Read) | T | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 21 | R/W High to PAS Asserted | T | 20 / — | 15 / — | 10 / 0 | ns |
| 27 | Data-In Valid to Clock Low (Data Setup) | T | 10 / — | 5 / — | 5 / — | ns |
| 27A | BERR-i/HALT-i Asserted to Clock Low (Late BERR/HALT Setup Time) (see Note c) | T | 25 / 60<sup>d</sup> | 20 / 45<sup>d</sup> | 15 / 35 | ns |
| 29 | DS Negated to Data-In Invalid (Data-In Hold Time) | T | 0 / — | 0 / — | 0 / — | ns |
| 29A | DS Negated to Data-In High Impedance | T | 0 / 80 | 0 / 60 | 0 / 50 | ns |
| 31<sup>l</sup> | DSACKx Asserted to Data-In Valid | T | — / 60 | — / 50 | — / 40 | ns |
| 31A<sup>m</sup> | DSACKx Asserted to DSACKx Valid (Assertion Skew) | T | — / 20 | — / 15 | — / 10 | ns |
| 40A | Clock High to DBDIS Negated (Read) | T | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 41A | Clock Low to DBDIS Asserted (Read (T)) (Write (O)) | T/O | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 44 | R/W Asserted to DBDIS Negated (Read or Write) | T | 20 / — | 15 / — | 10 / — | ns |
| 45A | DBDIS Width Negated (Read) | T | 80 / — | 60 / — | 50 / — | ns |
| 46 | R/W Width Asserted (Read or Write) | T | 180 / — | 150 / — | 125 / — | ns |
| 47A | Asynchronous Input Setup Time to Sampling Clock Edge | T | 10 / 60<sup>d</sup> | 5 / 45<sup>d</sup> | 5 / 35 | ns |
| 47B | PAS, DS Negated to Asynchronous Input Negated | T | 0 / 100 | 0 / 80 | 0 / 65 | ns |
| 48<sup>n</sup> | DSACKx-i Asserted to BERR-i/HALT-i Asserted (Late Bus Error or Retry) | T | — / 40 | — / 30 | — / 25 | ns |
| 59 | DBDIS High to R/W Low | T | 20 / — | 15 / — | 10 / — | ns |
| 60 | BERR-i Negated to HALT-i Invalid (Hold Time for Retry) | T | 0 / — | 0 / — | 0 / — | ns |

Every callout on the figure is cited for it in the tables' "Figure Ref." column, and every specification cited for it is drawn.

On these rows:

- **18**: Table 12-1 does not list 18 under R/W; it lists a specification 19, which the table does not have.
- **21**: The RC20 column prints a maximum of 0 against a minimum of 10, which cannot both hold; the RC12 and RC16 columns print an em dash for the maximum. Kept as printed.
- **27A**: Note d, printed against the RC12 and RC16 maxima, is worded for specification 47A only; the RC20 maximum carries no note.
- **47A**: The RC20 maximum carries no note d, where the other two do.

### Notes

- **b** In order to better understand the parameters given, a 'mode' identification is included with each specification: X indicates that this specification is valid in any operating mode whatever; T indicates that the MC68851 is the current bus master and is performing a table walk operation; M indicates that the MC68851 is mapping translations for the current bus master with the designation MS indicating that the master is operating synchronously with the MC68851, MA indicating an asynchronous master, and MX indicating that the parameter is valid for any type of logical master; O indicates that the parameter is valid for operations which access the internal registers of the MC68851.
- **d** The maximum value for parameter #47A is specified in order that the system designer may deterministically identify the clock edge on which an asynchronous input to the MC68851 will be recognized. Any signal that meets the minimum specified setup time to an appropriate clock edge (rising/falling) for that signal to be recognized on, and does not exceed the maximum time, is guaranteed to be recognized as asserted on that edge. Signals that do not meet the minimum setup time may or may not be recognized; signals that exceed the maximum specified setup time may be recognized on the previous rising/falling clock edge.
- **k** This number can be reduced to +/-5 nanoseconds if the strobes have equal load.
- **l** If the asynchronous setup time (#47) requirements are satisfied, the DSACKx low to data setup (#31) and DSACKx low to BERR low setup time (#48) can be ignored. The data must only satisfy the data-in to clock low setup time (#27) for the following clock cycle. BERR must only satisfy the late BERR low to clock low setup time (#27A) for the following clock cycle.
- **m** This parameter specifies the maximum allowable skew between DSACK0 to DSACK1 asserted or DSACK1 to DSACK0 asserted. Specification #47 must be met by either DSACK0 or DSACK1.
- **n** In the absence of DSACKx, BERR is an asynchronous input using the asynchronous input setup time (#47).
- **p** Actual value depends on the clock input waveform.

The figure is drawn by [`make-figure-svg.py`](make-figure-svg.py) and this page by [`make-figure-pages.py`](make-figure-pages.py).
