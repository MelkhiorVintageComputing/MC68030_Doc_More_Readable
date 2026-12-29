# Figure 12-6. CLA Timing

M68060 User's Manual, PDF page 352 (printed 12-10). Section 12 applies to the MC68060, MC68LC060 and MC68EC060 alike.

![Figure 12-6](figure-12-06-cla-timing.svg)

The horizontal axis is time, and the vertical grid lines fall every half CLK period: CLK rises on every second one, and BCLK - "not a pin signal name" but the CLK edges at which CLKEN is asserted - rises with it where CLKEN is asserted. The source breaks CLK between those edges, since BCLK may run at the full, half or quarter CLK rate; it is drawn here as a plain clock. The source places everything schematically - nothing is to scale - so read the ordering and what each callout measures from the drawing, and the numbers from the tables below. The edges were taken from the source page's vector paths, not by eye.

CLA is sampled asserted at the third reference edge and negated at the fourth (setup 64, hold 65); the source draws both rails between the two windows, and the second rail is dashed here.

The figure's note runs off the right edge of the page: "NOTE: Address and attributes refer to the following signals: A31-A0, SIZ1, SIZ0, R/W, TT1, TT0, TM2-TM0, TLN1, TLN" - Figure 12-3's note completes the list.

## Specifications marked on this figure

Each cell is *minimum / maximum*; an em dash is the manual's own "not specified". The output table has two columns per grade, "Pad Starts at 5.5 V" and "Pad Starts at V<sub>CC</sub>" (see its note 2). A value in bold is corrected by the erratum it links to; every limit comes from [`ac-electrical-specifications.csv`](ac-electrical-specifications.csv). The errata sheet (October 1996) predates the 75 MHz grade, whose columns are as printed.

Output AC timing specifications (§12.6):

| Spec | Characteristic | 50 MHz, pad 5.5 V | 50 MHz, pad VCC | 66 MHz, pad 5.5 V | 66 MHz, pad VCC | 75 MHz, pad 5.5 V | 75 MHz, pad VCC | Unit |
|---|---|--:|--:|--:|--:|--:|--:|---|
| 11<sup>4</sup> | BCLK to Address CIOUT, LOCK, LOCKE, R/W, SIZx, TLN, TMx, TTx, UPAx, BSx Valid (signal pre-driven) | — / — | 2 / 12.6 | — / — | 2 / 9.9 | — / — | 1.5 / 8.8 | nS |
| 12 | BCLK or CLK to Output Invalid (Output Hold) | 2 / — | 2 / — | 2 / — | 2 / — | 1.5 / — | 1.5 / — | nS |
| 13 | BCLK to TS Valid | 2 / 14.4 | 2 / 12.3 | 2 / 10.9 | 2 / 9.5 | 1.5 / 9.7 | 1.5 / 8.4 | nS |
| 14 | BCLK to TIP Valid | 2 / 15.4 | 2 / 13.5 | 2 / 11.8 | 2 / 10.4 | 1.5 / 10.5 | 1.5 / 9.2 | nS |
| 60 | BCLK to TS Invalid (Output Hold) | 2 / — | 2 / — | 2 / — | 2 / — | 1.5 / — | 1.5 / — | nS |

Errata touching these rows:

- [S5](README.md#erratum-s5) (every mask set) gives the minimum of 12 and 60: 2.5 ns at 50 MHz and 66 MHz. Superseded: this edition prints 2, the lower and so safer of the two for an output hold time, and that is kept.

Input AC timing specifications (§12.7):

| Spec | Characteristic | 50 MHz | 66 MHz | 75 MHz | Unit |
|---|---|--:|--:|--:|---|
| 64 | CLA Valid to BCLK (Setup) | 10 / — | 7 / — | 6.2 / — | nS |
| 65 | BCLK to CLA Invalid (Hold) | 2 / — | 2 / — | 2 / — | nS |

Notes printed under those tables:

- **1** Output timing is measured at the pin, assuming a capacitive load of 50 pF. A maximum load of 130 pF may be used, however. Characterization indicates that at 130 pF loads, output propagation delays are modified as follows: 50 MHz, Pad at VCC, multiply prop delay by 1.4; 50 MHz, Pad at 5.5 V, multiply prop delay by 1.6; 66 MHz, Pad at VCC, multiply prop delay by 1.3; 66 MHz, pad at 5.5 V, multiply prop delay by 1.4. Exceeding the 130-pF limit on any pin may affect long-term reliability and Motorola does not guarantee proper operation. *(output table: applies to no marker in the table)*
- **2** In a mixed supply system where the processor drives chips operating with 5-volt supply, the “Pad Starts at 5.5 V” column should be used, as it is possible that a three-state pin is at 5.5 volts when the processor begins to drive it. For a non three-state pin driven by the processor or a homogeneous 3.3-volt system, the “Pad Starts at Vcc” column must be used. This note does not apply to spec numbers 11, 11a, 40, and 40a. Refer to Note 5 for these specs. *(output table: applies to "Pad Starts at 5.5 V" column headings)*
- **3** BCLK is not a pin signal name. It is a virtual bus clock where the BCLK rising edge coincides with that of CLK when CLKEN is asserted. The BCLK falling edge is insignificant. An output timing reference to BCLK means that the specific output transitions only on rising CLK edges when CLKEN is asserted. A timing reference to CLK means that the output may transition off the rising CLK edge, regardless of CLKEN state. *(output table: applies to no marker in the table)*
- **4** When the processor drives these signals from a three-stated condition, use spec 11a or 40a. Use the “Pad Starts at VCC” column or “Pad Starts at 5.5 V” column as appropriate. Once these signals are driven, subsequent transitions are defined by spec 11 or 40. The “Pad Starts at 5.5 V” column has no entry for specs 11 and 40, since the processor only drives up to the VCC level. BR is never three-stated by the processor, and therefore, spec 40a does not apply. *(output table: applies to 11, 11a, 40, 40a)*
- BCLK is not a pin signal name. It is a virtual bus clock where the BCLK rising edge coincides with that of CLK when CLKEN is asserted. The BCLK falling edge is insignificant. An input timing reference to BCLK means that the specific input transitions only on rising CLK edges when CLKEN is asserted. A timing reference to CLK means that the input may transition off the rising CLK edge, regardless of CLKEN state. *(input table: applies to whole table)*

The figure is generated by `make-figure-svg.py`; this page by `make-figure-pages.py`.
