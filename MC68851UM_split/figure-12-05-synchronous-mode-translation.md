# Figure 12-5. Synchronous Mode Translation

MC68851 Paged Memory Management Unit User's Manual, Foldout-3 (PDF page 341 of `../MC68851_PMMU_Users_Manual_3ed_1988.pdf`; in this directory, part `21-timing-diagram-foldouts.pdf`).

![Figure 12-5](figure-12-05-synchronous-mode-translation.svg)

The horizontal axis is bus states: each grid line is a clock edge, rising at the start of the even states the source labels S0, S2 and S4. The line weights are the source's own key - heavy where the MC68851 drives a signal, medium for the main processor, light for an external device or alternate bus master - and a signal released to high impedance is drawn on the middle rail, light. Names are drawn without the overbars of the source; Table 3-2 gives which signals are active low. The source is schematic, nothing is to scale, so read the ordering and what each callout measures from the drawing, and the numbers from the table below. The edges were measured off a 300 dpi rendering of the scan against the clock row.

120A, "PAS Negated to Physical Address Invalid" for a synchronous master, is drawn on this figure, which shows a synchronous translation; the tables cite it for Figure 12-7 only, which draws 120B instead.

BERR, HALT and LBRO are drawn light while released and heavy once the MC68851 asserts them, as in the source. 115 and 116 share a dimension.

## Specifications marked on this figure

Each cell is *minimum / maximum*, as printed in §12.5 (clock input, printed page 12-3) and §12.6 (all bus operations, 12-4 to 12-8); an em dash is the manual's own "not specified". A letter in superscript is a note of the table, given in full below it; **Mode** is the table's own column (note b: T table walk, M mapping for a logical master - MS synchronous, MA asynchronous, MX either - O access to the MC68851's registers, X any). Every limit comes from [`ac-electrical-specifications.csv`](ac-electrical-specifications.csv).

| Spec | Characteristic | Mode | 12.5 MHz | 16.67 MHz | 20 MHz | Unit |
|---|---|---|--:|--:|--:|---|
| 84 | Clock Transition to HALT/BERR/LBRO Asserted (Logical Master Relinquish and Retry) | M | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 91 | Logical Address, FC, RMC, R/W Valid to Clock High (Setup) | MS/OS | 40 / — | 30 / — | 25 / — | ns |
| 92A | Logical Address, FC, RMC, R/W, Valid to LAS Asserted | MS/OS | 20 / — | 15 / — | 10 / — | ns |
| 93A | LAS Negated to Logical Address, FC, RMC, R/W Invalid (Synch Mode) | MS/OS | 20 / — | 15 / — | 10 / — | ns |
| 95 | Logical Address Valid to Physical Address Valid (Translation Cache Hit or CPU Space Cycle) | M | 0 / 50<sup>s</sup> | 0 / 45<sup>s</sup> | 0 / 38 | ns |
| 100 | LAS Asserted to Clock Low (Setup Time) | MS | 40 / — | 30 / — | 25 / — | ns |
| 103 | LAS Width Asserted | M | 1.5 / — | 1.5 / — | 1.5 / — | Clk Per |
| 104 | LAS, DS Width Negated | MS | 0.5 / — | 0.5 / — | 0.5 / — | Clk Per |
| 106 | LAS, DS Negated to ASYNCH Negated | M | 0 / — | 0 / — | 0 / — | ns |
| 107 | ASYNCH Negated to LAS, DS Asserted (for Synchronous Next Cycle) | M | 1.5 / — | 1.5 / — | 1.5 / — | Clk Per |
| 115 | Clock Low to PAS Asserted | MS | 0<sup>e</sup> / 35<sup>e</sup> | 0<sup>e</sup> / 25<sup>e</sup> | 0<sup>e</sup> / 20<sup>e</sup> | ns |
| 116 | Clock Transition (Rising or Falling Edge) to PAS Asserted | M | 0<sup>e</sup> / 35<sup>e</sup> | 0<sup>e</sup> / 25<sup>e</sup> | 0<sup>e</sup> / 20<sup>e</sup> | ns |
| 116A | Clock Low to CLI Asserted | M | 0<sup>e</sup> / 40<sup>e</sup> | 0<sup>e</sup> / 30<sup>e</sup> | 0<sup>e</sup> / 25<sup>e</sup> | ns |
| 117 | LAS Asserted to PAS Asserted (Synchronous Translation with ATC Hit) | MS | 0.5<sup>g</sup> / 1.5<sup>g</sup> | 0.5<sup>g</sup> / 1.5<sup>g</sup> | 0.5<sup>g</sup> / 1.5<sup>g</sup> | Clk Per |
| 118 | LAS Negated to PAS Negated | M | 0 / 20 | 0 / 15 | 0 / 10 | ns |
| 119 | Physical Address Valid to PAS Asserted | M | 20 / — | 15 / — | 10 / — | ns |
| 120A | PAS Negated to Physical Address Invalid | MS | 15 / — | 10 / — | 10 / — | ns |
| 122 | LAS Negated to PAS High Impedance (PBR Asserted by Alternate Physical Master) | M | — / 80 | — / 60 | — / 50 | ns |
| 128 | PAS Asserted to CLI Asserted (Not CPU Space Access) | M | — / 20 | — / 15 | — / 10 | ns |
| 129 | PAS Negated CLI Negated (Not CPU Space Access) | M | 5 / 40 | 5 / 30 | 5 / 25 | ns |

Against the tables' "Figure Ref." column: drawn here but not cited for this figure - 120A.

On these rows:

- **95**: Note s says the limit "can be reduced to 35 ns or 50 ns at 16.67 and 12.5 MHz, respectively"; 50 ns is the unreduced 12.5 MHz limit already printed.
- **129**: Printed without the "to": "PAS Negated CLI Negated".

### Notes

- **e** The actual assertion delay from the low-going clock edge that causes the strobe(s) to assert includes the time specified in the parameter plus any additional delay specified on D3/D4 during MC68851 configuration at RESET.
- **g** The actual assertion delay from the assertion of LAS is the time specified in the parameter plus any additional delay specified on D3/D4 during MC68851 configuration at RESET. This specification has a range of one clock period in order to allow for cases in which the CPU exhibits a best-case (minimum) assertion delay for the LAS signal relative to the clock while the MC68851 PAS or CLI outputs exhibit worst-case (maximum) assertion delays. When operating in the synchronous translation mode, the MC68851 asserts PAS (CLI) on the falling edge of the clock (plus additional specified delay) one clock period after the CPU drives LAS.
- **s** This specification can be reduced to 35 ns or 50 ns at 16.67 and 12.5 MHz, respectively for those bits of the logical address that are not translated by the MC68851. This includes all bits of the logical address if the MC68851 translation mechanism is disabled, and all bits, LAn, of the logical address (page size 2^m) such that n <= m.

The figure is drawn by [`make-figure-svg.py`](make-figure-svg.py) and this page by [`make-figure-pages.py`](make-figure-pages.py).
