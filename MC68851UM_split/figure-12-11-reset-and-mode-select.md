# Figure 12-11. Reset and Mode Select Timing Diagram

MC68851 Paged Memory Management Unit User's Manual, Foldout-9 (PDF page 353 of `../MC68851_PMMU_Users_Manual_3ed_1988.pdf`; in this directory, part `21-timing-diagram-foldouts.pdf`).

![Figure 12-11](figure-12-11-reset-and-mode-select.svg)

The horizontal axis is bus states: each grid line is a clock edge, rising at the start of the even states the source labels S0, S2 and S4. The line weights are the source's own key - heavy where the MC68851 drives a signal, medium for the main processor, light for an external device or alternate bus master - and a signal released to high impedance is drawn on the middle rail, light. Names are drawn without the overbars of the source; Table 3-2 gives which signals are active low. The source is schematic, nothing is to scale, so read the ordering and what each callout measures from the drawing, and the numbers from the table below. The edges were measured off a 300 dpi rendering of the scan against the clock row.

This figure is drawn in another style from the rest, and has no key: a square-wave clock, and rows in an unknown state hatched - crossed for DBDIS, BUS CONTROL and LAS, slanted for the data bus. Its unit of time is one clock cycle, not one bus state, and its line weights are copied as printed but say nothing about who drives what (LAS, an input, is drawn heavy). The break stands for the rest of the reset period: 79, the reset width once V<sub>CC</sub> is active and stable, is 512 clocks.

The source prints this figure turned a quarter-turn on its page.

## Specifications marked on this figure

Each cell is *minimum / maximum*, as printed in §12.5 (clock input, printed page 12-3) and §12.6 (all bus operations, 12-4 to 12-8); an em dash is the manual's own "not specified". A letter in superscript is a note of the table, given in full below it; **Mode** is the table's own column (note b: T table walk, M mapping for a logical master - MS synchronous, MA asynchronous, MX either - O access to the MC68851's registers, X any). Every limit comes from [`ac-electrical-specifications.csv`](ac-electrical-specifications.csv).

| Spec | Characteristic | Mode | 12.5 MHz | 16.67 MHz | 20 MHz | Unit |
|---|---|---|--:|--:|--:|---|
| 32 | RESET Input Transition Time | X | — / 2 | — / 2 | — / 2 | Clk Per |
| 79 | RESET Width Asserted (VCC Active and Stable) | X | 512 / — | 512 / — | 512 / — | Clk Per |
| 79A | RESET Width Asserted (VCC Stable > 512 Clocks) | X | 10 / — | 10 / — | 10 / — | Clk Per |
| 80 | RESET Asserted to Bus Control Signals Negated (VCC Active and Stable) | X | 0 / 4 | 0 / 4 | 0 / 4 | Clk Per |
| 81 | RESET Negated to LAS Asserted | X | 4 / — | 4 / — | 4 / — | Clk Per |
| 82 | RESET Negated to Mode Select Data Invalid (Hold) | X | 0 / — | 0 / — | 0 / — | ns |
| 83 | Mode Select Data Valid to RESET Negated (Setup) | X | 2 / — | 2 / — | 2 / 0 | Clk Per |

Every callout on the figure is cited for it in the tables' "Figure Ref." column, and every specification cited for it is drawn.

On these rows:

- **83**: The RC20 column prints a maximum of 0 against a minimum of 2, which cannot both hold; the RC12 and RC16 columns print an em dash for the maximum. Kept as printed.

The figure is drawn by [`make-figure-svg.py`](make-figure-svg.py) and this page by [`make-figure-pages.py`](make-figure-pages.py).
