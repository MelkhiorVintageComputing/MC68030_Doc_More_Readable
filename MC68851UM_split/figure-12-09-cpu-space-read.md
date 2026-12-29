# Figure 12-9. CPU Space Read From MC68851 or From Other Coprocessor (CLI Asserted by MC68851) Timing Diagram

MC68851 Paged Memory Management Unit User's Manual, Foldout-7 (PDF page 349 of `../MC68851_PMMU_Users_Manual_3ed_1988.pdf`; in this directory, part `21-timing-diagram-foldouts.pdf`).

![Figure 12-9](figure-12-09-cpu-space-read.svg)

The horizontal axis is bus states: each grid line is a clock edge, rising at the start of the even states the source labels S0, S2 and S4. The line weights are the source's own key - heavy where the MC68851 drives a signal, medium for the main processor, light for an external device or alternate bus master - and a signal released to high impedance is drawn on the middle rail, light. Names are drawn without the overbars of the source; Table 3-2 gives which signals are active low. The source is schematic, nothing is to scale, so read the ordering and what each callout measures from the drawing, and the numbers from the table below. The edges were measured off a 300 dpi rendering of the scan against the clock row.

The tables cite 40B for Figure 12-4 only and 41B for Figures 12-4 and 12-9, but Figure 12-9 draws 40B and not 41B. The figure is the likelier to be right: 40B, "Clock Low to DBDIS Negated", is given for a write by the MC68851 *or a read from it (O)* - which is this figure - while 41B is the clock-high-to-DBDIS-asserted time of a write the MC68851 initiates.

The data the MC68851 returns is drawn heavy between the lighter bus traffic before and after it, as in the source; Sw marks the wait states. The acknowledges are light while released and heavy while the MC68851 drives them.

## Specifications marked on this figure

Each cell is *minimum / maximum*, as printed in §12.5 (clock input, printed page 12-3) and §12.6 (all bus operations, 12-4 to 12-8); an em dash is the manual's own "not specified". A letter in superscript is a note of the table, given in full below it; **Mode** is the table's own column (note b: T table walk, M mapping for a logical master - MS synchronous, MA asynchronous, MX either - O access to the MC68851's registers, X any). Every limit comes from [`ac-electrical-specifications.csv`](ac-electrical-specifications.csv).

| Spec | Characteristic | Mode | 12.5 MHz | 16.67 MHz | 20 MHz | Unit |
|---|---|---|--:|--:|--:|---|
| 23 | Clock High to Data-Out Valid | T/O | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 25 | DS Negated to Data-Out Invalid | T/O | 20 / — | 15 / — | 10 / — | ns |
| 40B | Clock Low to DBDIS Negated (Write (T)) (Read (O)) | T/O | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 41A | Clock Low to DBDIS Asserted (Read (T)) (Write (O)) | T/O | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 53A | Data-Out Hold from LAS Negated | O | 0 / — | 0 / — | 0 / — | ns |
| 56 | DBDIS Asserted to Data Bus Impedance Change | O | 15 / — | 15 / — | 15 / — | ns |
| 56A | Data Bus Impedance Change to DBDIS Negated | O | 0 / — | 0 / — | 0 / — | ns |
| 92A | Logical Address, FC, RMC, R/W, Valid to LAS Asserted | MS/OS | 20 / — | 15 / — | 10 / — | ns |
| 92B | Logical Address, FC, RMC, R/W Valid to LAS Asserted | MA/OA | 0 / — | 0 / — | 0 / — | ns |
| 93A | LAS Negated to Logical Address, FC, RMC, R/W Invalid (Synch Mode) | MS/OS | 20 / — | 15 / — | 10 / — | ns |
| 93B | LAS Negated to Logical Address, FC, RMC, R/W Invalid (Asynch Mode) | MA/OA | 0 / — | 0 / — | 0 / — | ns |
| 95 | Logical Address Valid to Physical Address Valid (Translation Cache Hit or CPU Space Cycle) | M | 0 / 50<sup>s</sup> | 0 / 45<sup>s</sup> | 0 / 38 | ns |
| 96 | Size, Shared Address Valid to LAS Asserted (Access to MC68851 Register) | OS | 20 / — | 15 / — | 10 / — | ns |
| 97 | LAS Negated to Size, Shared Address Invalid (Access to MC68851 Register) | OS | 20 / — | 15 / — | 10 / — | ns |
| 110 | DSACKx-o Asserted to DSACKy-o Valid | O | 0 / 20<sup>r</sup> | 0 / 15<sup>r</sup> | 0 / 10<sup>r</sup> | ns |
| 111 | Clock High to DSACKx-o Asserted | O | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 112A | LAS Asserted to DSACKx-o Asserted | OS | 2.0 / 23 | 2.0 / 23 | 2.0 / 23 | Clk Per |
| 112B | LAS Asserted to DSACKx-o Asserted | OA | 2.0 / 26 | 2.0 / 26 | 2.0 / 26 | Clk Per |
| 113 | LAS Negated to DSACKx-o, BERR-o Negated | O | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 114 | LAS Negated to DSACKx-o, BERR-o High Impedance | O | 0 / 60 | 0 / 40 | 0 / 30 | ns |
| 116A | Clock Low to CLI Asserted | M | 0<sup>e</sup> / 40<sup>e</sup> | 0<sup>e</sup> / 30<sup>e</sup> | 0<sup>e</sup> / 25<sup>e</sup> | ns |
| 123 | Physical Address Valid to CLI Asserted (CPU Space Cycle Not Accessing MC68851) | M | 20 / — | 15 / — | 10 / — | ns |
| 124A | LAS Asserted to CLI Asserted (CPU Space Cycle Not Accessing MC68851) | MA | 0.5<sup>v</sup> / 3.0<sup>v</sup> | 0.5<sup>v</sup> / 3.0<sup>v</sup> | 0.5<sup>v</sup> / 3.0<sup>v</sup> | Clk Per |
| 124B | LAS Asserted to CLI Asserted (CPU Space Cycle Not Accessing MC68851) | MS | 0.5<sup>v</sup> / 1.5<sup>v</sup> | 0.5<sup>v</sup> / 1.5<sup>v</sup> | 0.5<sup>v</sup> / 1.5<sup>v</sup> | Clk Per |
| 126 | LAS Negated to CLI Negated (CPU Space Cycle Not Accessing MC68851) | M | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 127 | CLI Negated to Physical Address Invalid (CPU Space Cycle Not Accessing MC68851) | MS | 10 / — | 5 / — | 5 / — | ns |

Against the tables' "Figure Ref." column: drawn here but not cited for this figure - 40B; cited for this figure but not drawn on it - 41B.

On these rows:

- **95**: Note s says the limit "can be reduced to 35 ns or 50 ns at 16.67 and 12.5 MHz, respectively"; 50 ns is the unreduced 12.5 MHz limit already printed.
- **112A**: The maximum is printed 23 clock periods in all three columns.
- **112B**: The maximum is printed 26 clock periods in all three columns.

### Notes

- **e** The actual assertion delay from the low-going clock edge that causes the strobe(s) to assert includes the time specified in the parameter plus any additional delay specified on D3/D4 during MC68851 configuration at RESET.
- **r** This specification is valid only if the loading of the DSACKx outputs are equal (+/-50 pF).
- **s** This specification can be reduced to 35 ns or 50 ns at 16.67 and 12.5 MHz, respectively for those bits of the logical address that are not translated by the MC68851. This includes all bits of the logical address if the MC68851 translation mechanism is disabled, and all bits, LAn, of the logical address (page size 2^m) such that n <= m.
- **v** The actual assertion delay from the assertion of LAS is the time specified in the parameter plus a delay derived from the RESET configuration. Although the RESET configuration allows additional strobe delay in half clock increments, CLI will always be asserted relative to the falling edge of the clock and so can only be delayed by full clock increments. Therefore, if one or two 1/2 clock delay(s) is (are) specified in the RESET configuration, then CLI assertion will be delayed by one full clock.

The figure is drawn by [`make-figure-svg.py`](make-figure-svg.py) and this page by [`make-figure-pages.py`](make-figure-pages.py).
