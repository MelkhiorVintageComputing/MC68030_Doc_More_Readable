# Figure 12-6. Logical Master Relinquish and Retry Timing Diagram

MC68851 Paged Memory Management Unit User's Manual, Foldout-4 (PDF page 343 of `../MC68851_PMMU_Users_Manual_3ed_1988.pdf`; in this directory, part `21-timing-diagram-foldouts.pdf`).

![Figure 12-6](figure-12-06-logical-master-relinquish-and-retry.svg)

The horizontal axis is bus states: each grid line is a clock edge, rising at the start of the even states the source labels S0, S2 and S4. The line weights are the source's own key - heavy where the MC68851 drives a signal, medium for the main processor, light for an external device or alternate bus master - and a signal released to high impedance is drawn on the middle rail, light. Names are drawn without the overbars of the source; Table 3-2 gives which signals are active low. The source is schematic, nothing is to scale, so read the ordering and what each callout measures from the drawing, and the numbers from the table below. The edges were measured off a 300 dpi rendering of the scan against the clock row.

The source breaks every row between the thirteenth and fourteenth states ("time passes"); the break is drawn across the figure here.

84 is drawn here as on Figure 12-5, though the tables cite it for 12-5 only. Its own wording names this figure - "Clock Transition to HALT/BERR/LBRO Asserted (Logical Master Relinquish and Retry)" - so the citation is the likelier to be incomplete.

LBGI is an input, granted by the main processor, but the source draws it at the MC68851's heavy weight - Figure 12-7 draws it at the processor's. It is drawn as printed. BERR, HALT and LBGACK are drawn light while released and heavy while the MC68851 asserts them.

## Specifications marked on this figure

Each cell is *minimum / maximum*, as printed in §12.5 (clock input, printed page 12-3) and §12.6 (all bus operations, 12-4 to 12-8); an em dash is the manual's own "not specified". A letter in superscript is a note of the table, given in full below it; **Mode** is the table's own column (note b: T table walk, M mapping for a logical master - MS synchronous, MA asynchronous, MX either - O access to the MC68851's registers, X any). Every limit comes from [`ac-electrical-specifications.csv`](ac-electrical-specifications.csv).

| Spec | Characteristic | Mode | 12.5 MHz | 16.67 MHz | 20 MHz | Unit |
|---|---|---|--:|--:|--:|---|
| 65 | Clock Low to LBGACK-o, LBGO Asserted | X | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 66 | Clock Low to LBGACK-o, LBGO Negated | X | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 67 | LBGACK-o Asserted to LBRO Negated | T | 20 / 60 | 15 / 45 | 10 / 35 | ns |
| 68 | LBGACK-o Asserted to CLI Asserted | T | 0 / 80 | 0 / 60 | 0 / 50 | ns |
| 69 | CLI Negated to LBGACK-o Negated | T | 0 / 80 | 0 / 60 | 0 / 50 | ns |
| 70 | LBGACK-o Asserted to DBDIS Asserted | T | -20 / 20 | -15 / 15 | -10 / 10 | ns |
| 77 | LBGI Asserted to LBGACK-o Asserted | T | 1.5 / 3.5 | 1.5 / 3.5 | 1.5 / 3.5 | Clk Per |
| 84 | Clock Transition to HALT/BERR/LBRO Asserted (Logical Master Relinquish and Retry) | M | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 86A | LAS Asserted to HALT/BERR/LBRO Asserted (Logical Master Relinquish and Retry) | MS | 0.5 / 1.5<sup>g</sup> | 0.5 / 1.5<sup>g</sup> | 0.5 / 1.5<sup>g</sup> | Clk Per |
| 86B | LAS Asserted to HALT/BERR/LBRO Asserted (Logical Master Relinquish and Retry) | MA | 0.5 / 3.0<sup>f</sup> | 0.5 / 3.0<sup>f</sup> | 0.5 / 3.0<sup>f</sup> | Clk Per |
| 89 | HALT Negated to LBGACK-o Asserted | M | 20 / 60 | 15 / 45 | 10 / 35 | ns |
| 90 | LAS Negated to BERR-o Negated (Termination of Relinquish and Retry) | M | 0 / 40 | 0 / 30 | 0 / 25 | ns |

Against the tables' "Figure Ref." column: drawn here but not cited for this figure - 84.

On these rows:

- **86B**: The RC20 minimum is printed ".5".

### Notes

- **f** The actual assertion delay from the assertion of LAS when mapping in the asynchronous mode is the time specified in the parameter plus any additional delay specified on D3/D4 during MC68851 configuration at RESET.
- **g** The actual assertion delay from the assertion of LAS is the time specified in the parameter plus any additional delay specified on D3/D4 during MC68851 configuration at RESET. This specification has a range of one clock period in order to allow for cases in which the CPU exhibits a best-case (minimum) assertion delay for the LAS signal relative to the clock while the MC68851 PAS or CLI outputs exhibit worst-case (maximum) assertion delays. When operating in the synchronous translation mode, the MC68851 asserts PAS (CLI) on the falling edge of the clock (plus additional specified delay) one clock period after the CPU drives LAS.

The figure is drawn by [`make-figure-svg.py`](make-figure-svg.py) and this page by [`make-figure-pages.py`](make-figure-pages.py).
