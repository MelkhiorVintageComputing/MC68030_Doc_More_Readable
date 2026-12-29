# Figure 12-10. CPU Space Write to MC68851 or To Other Coprocessor (CLI Asserted by MC68851) Timing Diagram

MC68851 Paged Memory Management Unit User's Manual, Foldout-8 (PDF page 351 of `../MC68851_PMMU_Users_Manual_3ed_1988.pdf`; in this directory, part `21-timing-diagram-foldouts.pdf`).

![Figure 12-10](figure-12-10-cpu-space-write.svg)

The horizontal axis is bus states: each grid line is a clock edge, rising at the start of the even states the source labels S0, S2 and S4. The line weights are the source's own key - heavy where the MC68851 drives a signal, medium for the main processor, light for an external device or alternate bus master - and a signal released to high impedance is drawn on the middle rail, light. Names are drawn without the overbars of the source; Table 3-2 gives which signals are active low. The source is schematic, nothing is to scale, so read the ordering and what each callout measures from the drawing, and the numbers from the table below. The edges were measured off a 300 dpi rendering of the scan against the clock row.

The source breaks every row between the second and third wait states ("time passes"); the break is drawn across the figure here. Unlike Figure 12-9, this one puts the discs of 93A, 93B and 97 after the dimension rather than before it.

## Specifications marked on this figure

Each cell is *minimum / maximum*, as printed in §12.5 (clock input, printed page 12-3) and §12.6 (all bus operations, 12-4 to 12-8); an em dash is the manual's own "not specified". A letter in superscript is a note of the table, given in full below it; **Mode** is the table's own column (note b: T table walk, M mapping for a logical master - MS synchronous, MA asynchronous, MX either - O access to the MC68851's registers, X any). Every limit comes from [`ac-electrical-specifications.csv`](ac-electrical-specifications.csv).

| Spec | Characteristic | Mode | 12.5 MHz | 16.67 MHz | 20 MHz | Unit |
|---|---|---|--:|--:|--:|---|
| 92A | Logical Address, FC, RMC, R/W, Valid to LAS Asserted | MS/OS | 20 / — | 15 / — | 10 / — | ns |
| 92B | Logical Address, FC, RMC, R/W Valid to LAS Asserted | MA/OA | 0 / — | 0 / — | 0 / — | ns |
| 93A | LAS Negated to Logical Address, FC, RMC, R/W Invalid (Synch Mode) | MS/OS | 20 / — | 15 / — | 10 / — | ns |
| 93B | LAS Negated to Logical Address, FC, RMC, R/W Invalid (Asynch Mode) | MA/OA | 0 / — | 0 / — | 0 / — | ns |
| 95 | Logical Address Valid to Physical Address Valid (Translation Cache Hit or CPU Space Cycle) | M | 0 / 50<sup>s</sup> | 0 / 45<sup>s</sup> | 0 / 38 | ns |
| 96 | Size, Shared Address Valid to LAS Asserted (Access to MC68851 Register) | OS | 20 / — | 15 / — | 10 / — | ns |
| 97 | LAS Negated to Size, Shared Address Invalid (Access to MC68851 Register) | OS | 20 / — | 15 / — | 10 / — | ns |
| 108 | Data Valid to DS Asserted (Write Setup Time to MC68851) | O | 0 / — | 0 / — | 0 / — | ns |
| 109A | DS Negated to Data Invalid (Write Hold Time to MC68851) | O | 0 / — | 0 / — | 0 / — | ns |
| 109B | LAS Negated to Data High Impedance | O | 0 / 80 | 0 / 60 | 0 / 50 | ns |
| 110 | DSACKx-o Asserted to DSACKy-o Valid | O | 0 / 20<sup>r</sup> | 0 / 15<sup>r</sup> | 0 / 10<sup>r</sup> | ns |
| 111 | Clock High to DSACKx-o Asserted | O | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 112A | LAS Asserted to DSACKx-o Asserted | OS | 2.0 / 23 | 2.0 / 23 | 2.0 / 23 | Clk Per |
| 112B | LAS Asserted to DSACKx-o Asserted | OA | 2.0 / 26 | 2.0 / 26 | 2.0 / 26 | Clk Per |
| 113 | LAS Negated to DSACKx-o, BERR-o Negated | O | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 123 | Physical Address Valid to CLI Asserted (CPU Space Cycle Not Accessing MC68851) | M | 20 / — | 15 / — | 10 / — | ns |
| 124A | LAS Asserted to CLI Asserted (CPU Space Cycle Not Accessing MC68851) | MA | 0.5<sup>v</sup> / 3.0<sup>v</sup> | 0.5<sup>v</sup> / 3.0<sup>v</sup> | 0.5<sup>v</sup> / 3.0<sup>v</sup> | Clk Per |
| 124B | LAS Asserted to CLI Asserted (CPU Space Cycle Not Accessing MC68851) | MS | 0.5<sup>v</sup> / 1.5<sup>v</sup> | 0.5<sup>v</sup> / 1.5<sup>v</sup> | 0.5<sup>v</sup> / 1.5<sup>v</sup> | Clk Per |
| 126 | LAS Negated to CLI Negated (CPU Space Cycle Not Accessing MC68851) | M | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 127 | CLI Negated to Physical Address Invalid (CPU Space Cycle Not Accessing MC68851) | MS | 10 / — | 5 / — | 5 / — | ns |

Every callout on the figure is cited for it in the tables' "Figure Ref." column, and every specification cited for it is drawn.

On these rows:

- **95**: Note s says the limit "can be reduced to 35 ns or 50 ns at 16.67 and 12.5 MHz, respectively"; 50 ns is the unreduced 12.5 MHz limit already printed.
- **112A**: The maximum is printed 23 clock periods in all three columns.
- **112B**: The maximum is printed 26 clock periods in all three columns.

### Notes

- **r** This specification is valid only if the loading of the DSACKx outputs are equal (+/-50 pF).
- **s** This specification can be reduced to 35 ns or 50 ns at 16.67 and 12.5 MHz, respectively for those bits of the logical address that are not translated by the MC68851. This includes all bits of the logical address if the MC68851 translation mechanism is disabled, and all bits, LAn, of the logical address (page size 2^m) such that n <= m.
- **v** The actual assertion delay from the assertion of LAS is the time specified in the parameter plus a delay derived from the RESET configuration. Although the RESET configuration allows additional strobe delay in half clock increments, CLI will always be asserted relative to the falling edge of the clock and so can only be delayed by full clock increments. Therefore, if one or two 1/2 clock delay(s) is (are) specified in the RESET configuration, then CLI assertion will be delayed by one full clock.

The figure is drawn by [`make-figure-svg.py`](make-figure-svg.py) and this page by [`make-figure-pages.py`](make-figure-pages.py).
