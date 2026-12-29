# Figure 12-8. Other Signals Timing

M68060 User's Manual, PDF page 354 (printed 12-12). Section 12 applies to the MC68060, MC68LC060 and MC68EC060 alike.

![Figure 12-8](figure-12-08-other-signals-timing.svg)

The horizontal axis is time, and the vertical grid lines fall every half CLK period: CLK rises on every second one, and BCLK - "not a pin signal name" but the CLK edges at which CLKEN is asserted - rises with it where CLKEN is asserted. The source breaks CLK between those edges, since BCLK may run at the full, half or quarter CLK rate; it is drawn here as a plain clock. The source places everything schematically - nothing is to scale - so read the ordering and what each callout measures from the drawing, and the numbers from the tables below. The edges were taken from the source page's vector paths, not by eye.

The lower four rows are timed from CLK, not BCLK - specifications 50, 41d and 42d are "CLK to" or "to CLK" - and the source draws them under a CLK row of their own; the time axis is the same. The source's "time passes" breaks on RSTI, CDIS, MDIS, BB, BTT, IPEND and RSTO are left off.

## Specifications marked on this figure

Each cell is *minimum / maximum*; an em dash is the manual's own "not specified". The output table has two columns per grade, "Pad Starts at 5.5 V" and "Pad Starts at V<sub>CC</sub>" (see its note 2). A value in bold is corrected by the erratum it links to; every limit comes from [`ac-electrical-specifications.csv`](ac-electrical-specifications.csv). The errata sheet (October 1996) predates the 75 MHz grade, whose columns are as printed.

Output AC timing specifications (§12.6):

| Spec | Characteristic | 50 MHz, pad 5.5 V | 50 MHz, pad VCC | 66 MHz, pad 5.5 V | 66 MHz, pad VCC | 75 MHz, pad 5.5 V | 75 MHz, pad VCC | Unit |
|---|---|--:|--:|--:|--:|--:|--:|---|
| 12 | BCLK or CLK to Output Invalid (Output Hold) | 2 / — | 2 / — | 2 / — | 2 / — | 1.5 / — | 1.5 / — | nS |
| 50<sup>5</sup> | CLK to IPEND, PSTx, RSTO Valid | — / — | 2 / 13.5 | — / — | 2 / 10.4 | — / — | 1.5 / 9.2 | nS |

Errata touching these rows:

- [S5](README.md#erratum-s5) (every mask set) gives the minimum of 12: 2.5 ns at 50 MHz and 66 MHz. Superseded: this edition prints 2, the lower and so safer of the two for an output hold time, and that is kept.

Input AC timing specifications (§12.7):

| Spec | Characteristic | 50 MHz | 66 MHz | 75 MHz | Unit |
|---|---|--:|--:|--:|---|
| 41a | BB Valid to BCLK (Setup) | 10 / — | 7 / — | 6.2 / — | nS |
| 41c | CDIS, MDIS Valid to BCLK (Setup) | 10 / — | 7 / — | 6.2 / — | nS |
| 41d | IPLx Valid to CLK (Setup) | 2 / — | 2 / — | 2 / — | nS |
| 41d | IPLx Valid to CLK (Setup), leaving LPSTOP | **3**<sup>[S11](README.md#erratum-s11)</sup> / — | **3**<sup>[S11](README.md#erratum-s11)</sup> / — |  | nS |
| 41e | BTT Valid to BCLK (Setup) | 10 / — | 7 / — | 6.2 / — | nS |
| 42a | BCLK to BB Invalid (Hold) | 2 / — | 2 / — | 2 / — | nS |
| 42c | BCLK to CDIS, MDIS Invalid (Hold) | 2 / — | 2 / — | 2 / — | nS |
| 42d | CLK to IPLx Invalid (Hold) | **3**<sup>[P13](README.md#erratum-p13)</sup> / — | **3**<sup>[P13](README.md#erratum-p13)</sup> / — | 2 / — | nS |
| 42e | BCLK to BTT Invalid (Hold) | 2 / — | 2 / — | 2 / — | nS |
| 49 | BCLK to BB in High Impedance (MC68060 Assumes Bus Mastership) | — / 3 | — / 3 | — / 3 | nS |
| 51 | RSTI Valid to BCLK | 2 / — | 2 / — | 2 / — | nS |
| 51 | RSTI Valid to BCLK, leaving LPSTOP | **3**<sup>[S11](README.md#erratum-s11)</sup> / — | **3**<sup>[S11](README.md#erratum-s11)</sup> / — |  | nS |
| 52 | BCLK to RSTI Invalid (hold) | **5**<sup>[P9](README.md#erratum-p9)</sup> / — | **5**<sup>[P9](README.md#erratum-p9)</sup> / — | 2 / — | nS |

Errata touching these rows:

- [P9](README.md#erratum-p9) (mask sets 1F43G and 1G65V) corrects the minimum of 52: 5 ns at 50 MHz and 66 MHz; the manual prints 2. The corrected value is shown.
- [P13](README.md#erratum-p13) (mask sets 1F43G and 1G65V) corrects the minimum of 42d: 3 ns at 50 MHz and 66 MHz; the manual prints 2. The corrected value is shown.
- [S6](README.md#erratum-s6) (every mask set) gives the minimum of 41d and 51: 2 ns at 66 MHz, which this edition of the manual already prints.
- [S11](README.md#erratum-s11) (every mask set) adds a condition, the minimum of 41d and 51: 3 ns at 50 MHz and 66 MHz when leaving LPSTOP. The manual has no such row; it is added beside the unconditional one.

Notes printed under those tables:

- **1** Output timing is measured at the pin, assuming a capacitive load of 50 pF. A maximum load of 130 pF may be used, however. Characterization indicates that at 130 pF loads, output propagation delays are modified as follows: 50 MHz, Pad at VCC, multiply prop delay by 1.4; 50 MHz, Pad at 5.5 V, multiply prop delay by 1.6; 66 MHz, Pad at VCC, multiply prop delay by 1.3; 66 MHz, pad at 5.5 V, multiply prop delay by 1.4. Exceeding the 130-pF limit on any pin may affect long-term reliability and Motorola does not guarantee proper operation. *(output table: applies to no marker in the table)*
- **2** In a mixed supply system where the processor drives chips operating with 5-volt supply, the “Pad Starts at 5.5 V” column should be used, as it is possible that a three-state pin is at 5.5 volts when the processor begins to drive it. For a non three-state pin driven by the processor or a homogeneous 3.3-volt system, the “Pad Starts at Vcc” column must be used. This note does not apply to spec numbers 11, 11a, 40, and 40a. Refer to Note 5 for these specs. *(output table: applies to "Pad Starts at 5.5 V" column headings)*
- **3** BCLK is not a pin signal name. It is a virtual bus clock where the BCLK rising edge coincides with that of CLK when CLKEN is asserted. The BCLK falling edge is insignificant. An output timing reference to BCLK means that the specific output transitions only on rising CLK edges when CLKEN is asserted. A timing reference to CLK means that the output may transition off the rising CLK edge, regardless of CLKEN state. *(output table: applies to no marker in the table)*
- **5** “Pad Starts at 5.5 V" does not apply since these signals are always driven. *(output table: applies to 50)*
- BCLK is not a pin signal name. It is a virtual bus clock where the BCLK rising edge coincides with that of CLK when CLKEN is asserted. The BCLK falling edge is insignificant. An input timing reference to BCLK means that the specific input transitions only on rising CLK edges when CLKEN is asserted. A timing reference to CLK means that the input may transition off the rising CLK edge, regardless of CLKEN state. *(input table: applies to whole table)*

The figure is generated by `make-figure-svg.py`; this page by `make-figure-pages.py`.
