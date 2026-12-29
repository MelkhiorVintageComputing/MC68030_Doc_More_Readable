# Figure 12-4. MC68851 Initiated Write Cycle

MC68851 Paged Memory Management Unit User's Manual, Foldout-2 (PDF page 339 of `../MC68851_PMMU_Users_Manual_3ed_1988.pdf`; in this directory, part `21-timing-diagram-foldouts.pdf`).

![Figure 12-4](figure-12-04-mc68851-initiated-write-cycle.svg)

The horizontal axis is bus states: each grid line is a clock edge, rising at the start of the even states the source labels S0, S2 and S4. The line weights are the source's own key - heavy where the MC68851 drives a signal, medium for the main processor, light for an external device or alternate bus master - and a signal released to high impedance is drawn on the middle rail, light. Names are drawn without the overbars of the source; Table 3-2 gives which signals are active low. The source is schematic, nothing is to scale, so read the ordering and what each callout measures from the drawing, and the numbers from the table below. The edges were measured off a 300 dpi rendering of the scan against the clock row.

The address row is labelled "PA0-PA31, LA0-LA8, SIZ0/SIZ1, FC0-FC3" - Figure 12-3, drawing the same bus, has "PA8-PA31, A0-A7", which is what the MC68851 has: there are no PA0-PA7 or LA0-LA7 pins. The label is kept as printed.

64, DBDIS negated to data bus impedance change, is drawn twice, as in the source. BERR, HALT and the asynchronous inputs are asserted and not shown negated again.

## Specifications marked on this figure

Each cell is *minimum / maximum*, as printed in §12.5 (clock input, printed page 12-3) and §12.6 (all bus operations, 12-4 to 12-8); an em dash is the manual's own "not specified". A letter in superscript is a note of the table, given in full below it; **Mode** is the table's own column (note b: T table walk, M mapping for a logical master - MS synchronous, MA asynchronous, MX either - O access to the MC68851's registers, X any). Every limit comes from [`ac-electrical-specifications.csv`](ac-electrical-specifications.csv).

| Spec | Characteristic | Mode | 12.5 MHz | 16.67 MHz | 20 MHz | Unit |
|---|---|---|--:|--:|--:|---|
| 6 | Clock High to FC, Size, RMC, Physical Address, Shared Address Valid (see Note a) | T<sup>b</sup> | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 8 | Clock High to FC, Size, RMC, Physical Address, Shared Address Invalid | T | 0 / — | 0 / — | 0 / — | ns |
| 9 | Clock Transition to PAS Asserted | T | 0 / 35 | 0 / 25 | 0 / 20 | ns |
| 9B | Clock Transition to DS Asserted | T | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 11<sup>p</sup> | FC, Size, RMC, Physical Address, Shared Address Valid to PAS, DS Asserted | T | 20 / — | 15 / — | 10 / — | ns |
| 12 | Clock Low to PAS Negated | T | 0 / 35 | 0 / 25 | 0 / 20 | ns |
| 12A | Clock Low to DS Negated | T | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 13 | PAS, DS Negated to FC, Size, RMC, Physical Address, Shared Address Invalid (see Note u) | T | 20 / — | 15 / — | 10 / — | ns |
| 14 | PAS, DS (Read) Width Asserted | T | 120 / — | 100 / — | 85 / — | ns |
| 14A | DS Width Asserted (Write) | T | 50 / — | 40 / — | 35 / — | ns |
| 15 | PAS, DS Width Negated | T | 50 / — | 40 / — | 35 / — | ns |
| 17 | PAS, DS Negated to R/W Invalid (Read or Write) | T | 20 / — | 15 / — | 10 / — | ns |
| 20 | Clock High to R/W Low (Write) | T | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 22 | R/W Low to DS Asserted (Write) | T | 90 / — | 75 / — | 60 / — | ns |
| 23 | Clock High to Data-Out Valid | T/O | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 25 | DS Negated to Data-Out Invalid | T/O | 20 / — | 15 / — | 10 / — | ns |
| 26 | Data-Out Valid to DS Asserted | T | 20 / — | 15 / — | 10 / — | ns |
| 31A<sup>m</sup> | DSACKx Asserted to DSACKx Valid (Assertion Skew) | T | — / 20 | — / 15 | — / 10 | ns |
| 40B | Clock Low to DBDIS Negated (Write (T)) (Read (O)) | T/O | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 41B | Clock High to DBDIS Asserted (Write) | T | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 44 | R/W Asserted to DBDIS Negated (Read or Write) | T | 20 / — | 15 / — | 10 / — | ns |
| 45B<sup>o</sup> | DBDIS Width Negated (Write) | T | 160 / — | 120 / — | 100 / — | ns |
| 46 | R/W Width Asserted (Read or Write) | T | 180 / — | 150 / — | 125 / — | ns |
| 47A | Asynchronous Input Setup Time to Sampling Clock Edge | T | 10 / 60<sup>d</sup> | 5 / 45<sup>d</sup> | 5 / 35 | ns |
| 47B | PAS, DS Negated to Asynchronous Input Negated | T | 0 / 100 | 0 / 80 | 0 / 65 | ns |
| 48<sup>n</sup> | DSACKx-i Asserted to BERR-i/HALT-i Asserted (Late Bus Error or Retry) | T | — / 40 | — / 30 | — / 25 | ns |
| 53 | Data-Out Hold from Clock High | T/O | 0 / — | 0 / — | 0 / — | ns |
| 55 | R/W Low to Data Bus Impedance Change | T | 40 / — | 30 / — | 25 / — | ns |
| 63 | DS Negated to DBDIS Asserted (Write) | T | 20 / — | 15 / — | 10 / — | ns |
| 64 | DBDIS Negated to Data Bus Impedance Change (Write) | T | 20 / — | 15 / — | 10 / — | ns |

Every callout on the figure is cited for it in the tables' "Figure Ref." column, and every specification cited for it is drawn.

On these rows:

- **47A**: The RC20 maximum carries no note d, where the other two do.

### Notes

- **b** In order to better understand the parameters given, a 'mode' identification is included with each specification: X indicates that this specification is valid in any operating mode whatever; T indicates that the MC68851 is the current bus master and is performing a table walk operation; M indicates that the MC68851 is mapping translations for the current bus master with the designation MS indicating that the master is operating synchronously with the MC68851, MA indicating an asynchronous master, and MX indicating that the parameter is valid for any type of logical master; O indicates that the parameter is valid for operations which access the internal registers of the MC68851.
- **d** The maximum value for parameter #47A is specified in order that the system designer may deterministically identify the clock edge on which an asynchronous input to the MC68851 will be recognized. Any signal that meets the minimum specified setup time to an appropriate clock edge (rising/falling) for that signal to be recognized on, and does not exceed the maximum time, is guaranteed to be recognized as asserted on that edge. Signals that do not meet the minimum setup time may or may not be recognized; signals that exceed the maximum specified setup time may be recognized on the previous rising/falling clock edge.
- **m** This parameter specifies the maximum allowable skew between DSACK0 to DSACK1 asserted or DSACK1 to DSACK0 asserted. Specification #47 must be met by either DSACK0 or DSACK1.
- **n** In the absence of DSACKx, BERR is an asynchronous input using the asynchronous input setup time (#47).
- **o** DBDIS may stay asserted on consecutive write cycles (e.g., a retry of an MC68851 write operation).
- **p** Actual value depends on the clock input waveform.

The figure is drawn by [`make-figure-svg.py`](make-figure-svg.py) and this page by [`make-figure-pages.py`](make-figure-pages.py).
