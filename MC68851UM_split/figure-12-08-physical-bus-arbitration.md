# Figure 12-8. Physical Bus Arbitration Timing Diagram

MC68851 Paged Memory Management Unit User's Manual, Foldout-6 (PDF page 347 of `../MC68851_PMMU_Users_Manual_3ed_1988.pdf`; in this directory, part `21-timing-diagram-foldouts.pdf`).

![Figure 12-8](figure-12-08-physical-bus-arbitration.svg)

The horizontal axis is bus states: each grid line is a clock edge, rising at the start of the even states the source labels S0, S2 and S4. The line weights are the source's own key - heavy where the MC68851 drives a signal, medium for the main processor, light for an external device or alternate bus master - and a signal released to high impedance is drawn on the middle rail, light. Names are drawn without the overbars of the source; Table 3-2 gives which signals are active low. The source is schematic, nothing is to scale, so read the ordering and what each callout measures from the drawing, and the numbers from the table below. The edges were measured off a 300 dpi rendering of the scan against the clock row.

The source's Note 1, on the LAS row: "This depiction of LAS is inconsistent with the MC68851 bus cycle depicted but is included to show signal relationships when the MC68851 is performing a translation."

The source's ruler labels every state of the first bus cycle, S0 to S5, unlike the other figures. §12.6's introduction says a CPU space access is "shown in Figure 12-8"; it is this figure, physical bus arbitration - CPU space accesses are Figures 12-9 and 12-10.

## Specifications marked on this figure

Each cell is *minimum / maximum*, as printed in §12.5 (clock input, printed page 12-3) and §12.6 (all bus operations, 12-4 to 12-8); an em dash is the manual's own "not specified". A letter in superscript is a note of the table, given in full below it; **Mode** is the table's own column (note b: T table walk, M mapping for a logical master - MS synchronous, MA asynchronous, MX either - O access to the MC68851's registers, X any). Every limit comes from [`ac-electrical-specifications.csv`](ac-electrical-specifications.csv).

| Spec | Characteristic | Mode | 12.5 MHz | 16.67 MHz | 20 MHz | Unit |
|---|---|---|--:|--:|--:|---|
| 7 | Clock High to FC, Size, RMC, Data-Out, Physical Address, Shared Address High Impedance | T | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 33 | Clock Low to PBG Asserted | X | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 34 | Clock Low to PBG Negated | X | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 35A | PBR Asserted to PBG Asserted (RMC Not Asserted) | T | 1.5 / 3.5 | 1.5 / 3.5 | 1.5 / 3.5 | Clk Per |
| 35B | PBR Asserted to PBG Asserted (RMC Not Asserted) | M | 1.5 / 5.5 | 1.5 / 5.5 | 1.5 / 5.5 | Clk Per |
| 36 | PBR Negated to PBG Negated (Transient or Spurious Request) | X | 1.5 / 3.5 | 1.5 / 3.5 | 1.5 / 3.5 | Clk Per |
| 37 | PBGACK Asserted to PBG Negated | X | 1.5 / 3.5 | 1.5 / 3.5 | 1.5 / 3.5 | Clk Per |
| 39 | PBG Width Negated | X | 1.5 / — | 1.5 / — | 1.5 / — | Clk Per |
| 39A | PBG Width Asserted | X | 1.5 / — | 1.5 / — | 1.5 / — | Clk Per |
| 43 | PBGACK Negated to PAS, Physical Address Impedance Change (see Note j) | X | 0.5 / 2.5 | 0.5 / 2.5 | 0.5 / 2.5 | Clk Per |
| 47A | Asynchronous Input Setup Time to Sampling Clock Edge | T | 10 / 60<sup>d</sup> | 5 / 45<sup>d</sup> | 5 / 35 | ns |
| 122 | LAS Negated to PAS High Impedance (PBR Asserted by Alternate Physical Master) | M | — / 80 | — / 60 | — / 50 | ns |

Every callout on the figure is cited for it in the tables' "Figure Ref." column, and every specification cited for it is drawn.

On these rows:

- **35B**: Worded identically to 35A, parenthesis included; the two differ only in mode (T against M) and in the maximum.
- **47A**: The RC20 maximum carries no note d, where the other two do.

### Notes

- **d** The maximum value for parameter #47A is specified in order that the system designer may deterministically identify the clock edge on which an asynchronous input to the MC68851 will be recognized. Any signal that meets the minimum specified setup time to an appropriate clock edge (rising/falling) for that signal to be recognized on, and does not exceed the maximum time, is guaranteed to be recognized as asserted on that edge. Signals that do not meet the minimum setup time may or may not be recognized; signals that exceed the maximum specified setup time may be recognized on the previous rising/falling clock edge.

The figure is drawn by [`make-figure-svg.py`](make-figure-svg.py) and this page by [`make-figure-pages.py`](make-figure-pages.py).
