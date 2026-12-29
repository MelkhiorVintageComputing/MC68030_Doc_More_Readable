# Figure 12-7. Logical Bus Arbitration by Asynchronous Master Timing Diagram

MC68851 Paged Memory Management Unit User's Manual, Foldout-5 (PDF page 345 of `../MC68851_PMMU_Users_Manual_3ed_1988.pdf`; in this directory, part `21-timing-diagram-foldouts.pdf`).

![Figure 12-7](figure-12-07-logical-bus-arbitration-by-asynchronous-master.svg)

The horizontal axis is bus states: each grid line is a clock edge, rising at the start of the even states the source labels S0, S2 and S4. The line weights are the source's own key - heavy where the MC68851 drives a signal, medium for the main processor, light for an external device or alternate bus master - and a signal released to high impedance is drawn on the middle rail, light. Names are drawn without the overbars of the source; Table 3-2 gives which signals are active low. The source is schematic, nothing is to scale, so read the ordering and what each callout measures from the drawing, and the numbers from the table below. The edges were measured off a 300 dpi rendering of the scan against the clock row.

**47C** is printed on this figure - the setup of LAS to the clock edge that samples it - but neither AC table has a row 47C, and Table 12-1 does not list it.

The tables cite 120A for this figure; it draws 120B, the asynchronous one, and 120A is on Figure 12-5.

LBGI and LBGO are drawn at both levels after their last edges, as in the source: either may be asserted for the next arbitration.

## Specifications marked on this figure

Each cell is *minimum / maximum*, as printed in §12.5 (clock input, printed page 12-3) and §12.6 (all bus operations, 12-4 to 12-8); an em dash is the manual's own "not specified". A letter in superscript is a note of the table, given in full below it; **Mode** is the table's own column (note b: T table walk, M mapping for a logical master - MS synchronous, MA asynchronous, MX either - O access to the MC68851's registers, X any). Every limit comes from [`ac-electrical-specifications.csv`](ac-electrical-specifications.csv).

| Spec | Characteristic | Mode | 12.5 MHz | 16.67 MHz | 20 MHz | Unit |
|---|---|---|--:|--:|--:|---|
| 65 | Clock Low to LBGACK-o, LBGO Asserted | X | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 66 | Clock Low to LBGACK-o, LBGO Negated | X | 0 / 40 | 0 / 30 | 0 / 25 | ns |
| 71 | LBGI Asserted to LBGO Asserted | X | 1.5 / 12.5<sup>h</sup> | 1.5 / 12.5<sup>h</sup> | 1.5 / 12.5<sup>h</sup> | Clk Per |
| 72 | LBRI Negated to LBGO Negated | X | 1.5 / 3.5 | 1.5 / 3.5 | 1.5 / 3.5 | Clk Per |
| 73 | LBGO Width Asserted | X | 40 / — | 30 / — | 25 / — | ns |
| 74 | LBGO Width Negated | X | 40 / — | 30 / — | 25 / — | ns |
| 75 | LBGI Negated to LBGO Negated | X | 1.5 / 3.5 | 1.5 / 3.5 | 1.5 / 3.5 | Clk Per |
| 92B | Logical Address, FC, RMC, R/W Valid to LAS Asserted | MA/OA | 0 / — | 0 / — | 0 / — | ns |
| 93B | LAS Negated to Logical Address, FC, RMC, R/W Invalid (Asynch Mode) | MA/OA | 0 / — | 0 / — | 0 / — | ns |
| 95 | Logical Address Valid to Physical Address Valid (Translation Cache Hit or CPU Space Cycle) | M | 0 / 50<sup>s</sup> | 0 / 45<sup>s</sup> | 0 / 38 | ns |
| 103 | LAS Width Asserted | M | 1.5 / — | 1.5 / — | 1.5 / — | Clk Per |
| 104A | LAS, DS Width Negated | MA | 30 / — | 20 / — | 10 / — | ns |
| 105 | ASYNC Asserted to LAS, DS Asserted | M | 1.5 / — | 1.5 / — | 1.5 / — | Clk Per |
| 106 | LAS, DS Negated to ASYNCH Negated | M | 0 / — | 0 / — | 0 / — | ns |
| 116 | Clock Transition (Rising or Falling Edge) to PAS Asserted | M | 0<sup>e</sup> / 35<sup>e</sup> | 0<sup>e</sup> / 25<sup>e</sup> | 0<sup>e</sup> / 20<sup>e</sup> | ns |
| 118 | LAS Negated to PAS Negated | M | 0 / 20 | 0 / 15 | 0 / 10 | ns |
| 120B | PAS Negated to Physical Address Invalid | MA | 0 / — | 0 / — | 0 / — | ns |
| 121 | LAS Asserted to PAS Asserted (Asynchronous Operation Only) | M | 0.5<sup>f</sup> / 3.0<sup>i</sup> | 0.5<sup>f</sup> / 3.0<sup>i</sup> | 0.5<sup>f</sup> / 3.0<sup>i</sup> | Clk Per |

Printed on the figure but in neither AC table: **47C**.

Against the tables' "Figure Ref." column: cited for this figure but not drawn on it - 120A.

On these rows:

- **95**: Note s says the limit "can be reduced to 35 ns or 50 ns at 16.67 and 12.5 MHz, respectively"; 50 ns is the unreduced 12.5 MHz limit already printed.

### Notes

- **e** The actual assertion delay from the low-going clock edge that causes the strobe(s) to assert includes the time specified in the parameter plus any additional delay specified on D3/D4 during MC68851 configuration at RESET.
- **f** The actual assertion delay from the assertion of LAS when mapping in the asynchronous mode is the time specified in the parameter plus any additional delay specified on D3/D4 during MC68851 configuration at RESET.
- **h** The worst case assertion delay for this specification can be reduced to 5.5 clock periods if the early processing startup mode of operation is disabled (refer to 4.1.2.5 EARLY PROCESSING STARTUP (D6)).
- **i** This maximum can be reduced to 2.5 clock periods if the logical address strobe (LAS) high time (negated period) is one clock period or greater.
- **s** This specification can be reduced to 35 ns or 50 ns at 16.67 and 12.5 MHz, respectively for those bits of the logical address that are not translated by the MC68851. This includes all bits of the logical address if the MC68851 translation mechanism is disabled, and all bits, LAn, of the logical address (page size 2^m) such that n <= m.

The figure is drawn by [`make-figure-svg.py`](make-figure-svg.py) and this page by [`make-figure-pages.py`](make-figure-pages.py).
