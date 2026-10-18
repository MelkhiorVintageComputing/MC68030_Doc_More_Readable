# Figure 11-5. Snoop Hit Timing

M68040 User's Manual. The source draws this figure as Figure 11-5 (PDF page 337, MC68040), Figure A-7 (PDF page 374, MC68LC040), Figure B-10 (PDF page 394, MC68EC040), Figure C-15 (PDF page 422, MC68040V/MC68EC040V).

![Figure 11-5](figure-11-05-snoop-hit-timing.svg)

The horizontal axis is time, measured from BCLK: BCLK rises at each grid line it crosses going up. The source places everything schematically - nothing is to scale - so read the ordering and what each callout measures from the drawing, and the numbers from the tables below.

## Specifications marked on this figure

Each cell is *minimum / maximum*, as printed; an em dash is the manual's own "not specified". A part missing from a section below has no such table. Every limit comes from [`ac-electrical-specifications.csv`](ac-electrical-specifications.csv).

### MC68040

Output AC timing:

| Spec | Characteristic | 25 MHz large | 25 MHz small | 33 MHz large | 33 MHz small | 40 MHz large | 40 MHz small | Unit |
|---|---|--:|--:|--:|--:|--:|--:|---|
| 12 | BCLK to Output Invalid (Output Hold) | 9 / — | 9 / — | 6.50 / — | 6.50 / — | 5.25 / — | 5.25 / — | ns |
| 18<sup>4</sup> | BCLK to Data Out Valid | 9 / 23 | 9 / 32 | 6.50 / 20 | 6.50 / 27 | 5.25 / 18 | 5.25 / 26 | ns |
| 19<sup>4</sup> | BCLK to Data Out Invalid (Output Hold) | 9 / — | 9 / — | 6.50 / — | 6.50 / — | 5.25 / — | 5.25 / — | ns |
| 20<sup>3,4</sup> | BCLK to Output Low Impedance | 9 / — | 9 / — | 6.50 / — | 6.50 / — | 5.25 / — | 5.25 / — | ns |
| 21<sup>5</sup> | BCLK to Data-Out High Impedance | 9 / 20 | 9 / 20 | 6.50 / 17 | 6.50 / 17 | 5.25 / 16 | 5.25 / 16 | ns |
| 39 | BCLK to BB, TA, TIP High Impedance | 19 / 28 | 19 / 28 | 14 / 23 | 14 / 23 | 11.5 / 22 | 11.5 / 22 | ns |
| 43 | BCLK to MI Valid | 9 / 21 | 9 / 30 | 6.50 / 18 | 6.50 / 25 | 5.25 / 17 | 5.25 / 24 | ns |
| 48 | BCLK to TA Valid | 9 / 21 | 9 / 30 | 6.50 / 18 | 6.50 / 25 | 5.25 / 17 | 5.25 / 24 | ns |

Input AC timing:

| Spec | Characteristic | 25 MHz | 33 MHz | 40 MHz | Unit |
|---|---|--:|--:|--:|---|
| 15 | Data-In Valid to BCLK (Setup) | 5 / — | 4 / — | 3 / — | ns |
| 16 | BCLK to Data-In Invalid (Hold) | 4 / — | 4 / — | 3 / — | ns |
| 41a | BB Valid to BCLK (Setup) | 7 / — | 7 / — | 7 / — | ns |
| 42 | BCLK to BB, BG, CDIS, IPLx, MDIS Invalid (Hold) | 2 / — | 2 / — | 2 / — | ns |
| 44a | Address Valid to BCLK (Setup) | 8 / — | 7 / — | 7 / — | ns |
| 44b | SIZx Valid to BCLK (Setup) | 12 / — | 8 / — | 8 / — | ns |
| 44c | TTx Valid to BCLK (Setup) | 6 / — | 8.5 / — | 8.5 / — | ns |
| 44d | R/W Valid to BCLK (Setup) | 6 / — | 5 / — | 5 / — | ns |
| 44e | SCx Valid to BCLK (Setup) | 10 / — | 11 / — | 8 / — | ns |
| 45 | BCLK to Address,SIZx, TTx, R/W, SCx Invalid (Hold) | 2 / — | 2 / — | 2 / — | ns |
| 46 | TS Valid to BCLK (Setup) | 5 / — | 9 / — | 7 / — | ns |
| 47 | BCLK to TS Invalid (Hold) | 2 / — | 2 / — | 2 / — | ns |
| 49 | BCLK to BB High Impedance (MC68040 Assumes Bus Mastership) | — / 9 | — / 9 | — / 9 | ns |

Notes printed under those tables:

- **1** Output timing is specified for a valid signal measured at the pin. Large buffer timing is specified driving a 50 Ω transmission line with a length characterized by a 2.5-ns one-way propagation delay, terminated through 50 Ω to 2.5 V. Large buffer output impedance is 4–12 Ω, resulting in incident wave switching for this environment. All large buffer outputs must be terminated to guarantee operation. *(output table: applies to the large-buffer columns)*
- **2** Small buffer timing is specified driving an unterminated 30Ω transmission line with a length characterized by a 2.5 ns one-way propagation delay. Small buffer output impedance is typically 30 Ω; the small buffer specifications include approximately 5 ns for the signal to propagate the length of the transmission line and back. *(output table: applies to the small-buffer columns)*
- **3** Timing specifications 11, 20, and 38 for address bus output timing apply when normal bus operation is selected. Specifications 26, 27, and 28 should be used when the multiplexed bus mode of operation is enabled. *(output table)*
- **4** Timing specifications 18 and 19 for data bus output timing apply when normal bus operation is selected. Specifications 28 and 29 should be used when the multiplexed bus mode of operation is enabled. *(output table)*
- **5** Timing specifications 21, 27, 28, and 29 are measured from BCLK edges. By design, the MC68040 cannot drive address and data simultaneously during multiplexed operations. *(output table)*

### MC68LC040

Output AC timing:

| Spec | Characteristic | 20 MHz | 25 MHz | 33 MHz | 40 MHz | Unit |
|---|---|--:|--:|--:|--:|---|
| 12 | BCLK to Output Invalid (Output Hold) | 11.5 / — | 9 / — | 6.5 / — | 5.25 / — | nS |
| 18 | BCLK to Data-Out Valid | 11.5 / 37 | 9 / 32 | 6.5 / 27 | 5.25 / 26 | nS |
| 19 | BCLK to Data-Out Invalid (Output Hold) | 11.5 / — | 9 / — | 6.5 / — | 5.25 / — | nS |
| 20 | BCLK to Output Low Impedance | 11.5 / — | 9 / — | 6.5 / — | 5.25 / — | nS |
| 21 | BCLK to Data-Out High Impedance | 11.5 / 25 | 9 / 20 | 6.5 / 17 | 5.25 / 16 | nS |
| 39 | BCLK to BB, TA, TIP High Impedance | 23 / 33 | 19 / 28 | 14 / 25 | 11.5 / 22 | nS |
| 43 | BCLK to MI Valid | 11.5 / 35 | 9 / 30 | 6.5 / 25 | 5.25 / 24 | nS |
| 48 | BCLK to TA Valid | 11.5 / 35 | 9 / 30 | 6.5 / 25 | 5.25 / 24 | nS |

Input AC timing:

| Spec | Characteristic | 20 MHz | 25 MHz | 33 MHz | 40 MHz | Unit |
|---|---|--:|--:|--:|--:|---|
| 15 | Data-In Valid to BCLK (Setup) | 6 / — | 5 / — | 4 / — | 3 / — | nS |
| 16 | BCLK to Data-In Invalid (Hold) | 5 / — | 4 / — | 4 / — | 3 / — | nS |
| 41a | BB Valid to BCLK (Setup) | 8 / — | 7 / — | 7 / — | 7 / — | nS |
| 42 | BCLK to BB, BG, CDIS, MDIS, IPLÅ Invalid (Hold) | 2.5 / — | 2 / — | 2 / — | 2 / — | nS |
| 44a | Address Valid to BCLK (Setup) | 10 / — | 8 / — | 7 / — | 7 / — | nS |
| 44b | SIZx Valid to BCLK (Setup) | 15 / — | 12 / — | 8 / — | 8 / — | nS |
| 44c | TTx Valid to BCLK (Setup) | 7.5 / — | 6 / — | 8.5 / — | 8.5 / — | nS |
| 44d | R/W Valid to BCLK (Setup) | 7.7 / — | 6 / — | 5 / — | 5 / — | nS |
| 44e | SCx Valid to BCLK (Setup) | 12.5 / — | 10 / — | 11 / — | 8 / — | nS |
| 45 | BCLK to Address SIZx, TTx, R/W, SCx Invalid (Hold) | 2.5 / — | 2 / — | 2 / — | 2 / — | nS |
| 46 | TS Valid to BCLK (Setup) | 6 / — | 5 / — | 9 / — | 7 / — | nS |
| 47 | BCLK to TS Invalid (Hold) | 2.5 / — | 2 / — | 2 / — | 2 / — | nS |
| 49 | BCLK to BB High Impedance (MC68LC040 Assumes Bus Mastership) | — / 11 | — / 9 | — / 9 | — / 9 | nS |

Notes printed under those tables:

- **&ast;** Output timing is specified for a valid signal measured at the pin.Timing is specified driving an unterminated 30-Ω transmission line with a length characterized by a 2.5-nS one-way propagation delay. Buffer output impedance is typically 30 Ω; the buffer specifications include approximately 5 nS for the signal to propagate the length of the transmission line and back. *(output table: applies to the whole table)*

### MC68EC040

Output AC timing:

| Spec | Characteristic | 20 MHz | 25 MHz | 33 MHz | 40 MHz | Unit |
|---|---|--:|--:|--:|--:|---|
| 12 | BCLK to Output Invalid (Output Hold) | 11.5 / — | 9 / — | 6.5 / — | 5.25 / — | nS |
| 18 | BCLK to Data-Out Valid | 11.5 / 37 | 9 / 32 | 6.5 / 27 | 5.25 / 26 | nS |
| 19 | BCLKtoData-OutInvalid(Output Hold) | 11.5 / — | 9 / — | 6.5 / — | 5.25 / — | nS |
| 20 | BCLK to Output Low Impedance | 11.5 / — | 9 / — | 6.5 / — | 5.25 / — | nS |
| 21 | BCLK to Data-Out High Imped- ance | 11.5 / 25 | 9 / 20 | 6.5 / 17 | 5.25 / 16 | nS |
| 39 | BCLK to BB, TA, TIP High Imped- ance | 23 / 33 | 19 / 28 | 14 / 25 | 11.5 / 22 | nS |
| 43 | BCLK to MI Valid | 11.5 / 35 | 9 / 30 | 6.5 / 25 | 5.25 / 24 | nS |
| 48 | BCLK to TA Valid | 11.5 / 35 | 9 / 30 | 6.5 / 25 | 5.25 / 24 | nS |

Input AC timing:

| Spec | Characteristic | 20 MHz | 25 MHz | 33 MHz | 40 MHz | Unit |
|---|---|--:|--:|--:|--:|---|
| 15 | Data-In Valid to BCLK (Setup) | 6 / — | 5 / — | 4 / — | 3 / — | nS |
| 16 | BCLK to Data-In Invalid (Hold) | 5 / — | 4 / — | 4 / — | 3 / — | nS |
| 41a | BB Valid to BCLK (Setup) | 8 / — | 7 / — | 7 / — | 7 / — | nS |
| 42 | BCLK to BB, BG, CDIS, IPLÅ In- valid (Hold) | 2.5 / — | 2 / — | 2 / — | 2 / — | nS |
| 44a | Address Valid to BCLK (Setup) | 10 / — | 8 / — | 7 / — | 7 / — | nS |
| 44b | SIZx Valid to BCLK (Setup) | 15 / — | 12 / — | 8 / — | 8 / — | nS |
| 44c | TTx Valid to BCLK (Setup) | 7.5 / — | 6 / — | 8.5 / — | 8.5 / — | nS |
| 44d | R/W Valid to BCLK (Setup) | 7.7 / — | 6 / — | 5 / — | 5 / — | nS |
| 44e | SCx Valid to BCLK (Setup) | 12.5 / — | 10 / — | 11 / — | 8 / — | nS |
| 45 | BCLK to Address SIZx, TTx, R/W, SCx Invalid (Hold) | 2.5 / — | 2 / — | 2 / — | 2 / — | nS |
| 46 | TS Valid to BCLK (Setup) | 6 / — | 5 / — | 9 / — | 7 / — | nS |
| 47 | BCLK to TS Invalid (Hold) | 2.5 / — | 2 / — | 2 / — | 2 / — | nS |
| 49 | BCLK to BB High Impedance (MC68EC040 Assumes Bus Mastership) | — / 11 | — / 9 | — / 9 | — / 9 | nS |

Notes printed under those tables:

- **&ast;** Output timing is specified for a valid signal measured at the pin.Timing is specified driving an unterminated 30-Ω transmission line with a length characterized by a 2.5-nS one-way propagation delay. Buffer output impedance is typically 30 Ω; the buffer specifications include approximately 5 nS for the signal to propagate the length of the transmission line and back. *(output table: applies to the whole table)*

### MC68040V/MC68EC040V

Output AC timing:

| Spec | Characteristic | 0–16.67 MHz | 25 MHz | 33 MHz | Unit |
|---|---|--:|--:|--:|---|
| 12 | BCLK to Output Invalid (Output Hold) | 9 / — | 9 / — | 6.5 / — | ns |
| 18 | BCLK to Data-Out Valid | 9 / 32 | 9 / 32 | 6.5 / 27 | ns |
| 19 | BCLK to Data-Out Invalid (Output Hold) | 9 / — | 9 / — | 6.5 / — | ns |
| 20 | BCLK to Output Low Impedance | 9 / — | 9 / — | 6.5 / — | ns |
| 21 | BCLK to Data-Out High Impedance | 9 / 20 | 9 / 20 | 6.5 / 17 | ns |
| 39 | BCLK to BB, TA, TIP High Impedance | 19 / 28 | 19 / 28 | 14 / 25 | ns |
| 43 | BCLK to MI Valid | 9 / 30 | 9 / 30 | 6.5 / 25 | ns |
| 48 | BCLK to TA Valid | 9 / 30 | 9 / 30 | 6.5 / 25 | ns |

Input AC timing:

| Spec | Characteristic | 0–16.67 MHz | 25 MHz | 33 MHz | Unit |
|---|---|--:|--:|--:|---|
| 15 | Data-In Valid to BCLK (Setup) | 5 / — | 5 / — | 4 / — | ns |
| 16 | BCLK to Data-In Invalid (Hold) | 4 / — | 4 / — | 4 / — | ns |
| 41a | BB Valid to BCLK (Setup) | 7 / — | 7 / — | 7 / — | ns |
| 42 | BCLK to BB, BG, CDIS, MDIS*, IPLx Invalid (Hold) | 2 / — | 2 / — | 2 / — | ns |
| 44a | Address Valid to BCLK (Setup) | 8 / — | 8 / — | 7 / — | ns |
| 44b | SIZx Valid to BCLK (Setup) | 12 / — | 12 / — | 8 / — | ns |
| 44c | TTx Valid to BCLK (Setup) | 6 / — | 6 / — | 8.5 / — | ns |
| 44d | R/W Valid to BCLK (Setup) | 6 / — | 6 / — | 5 / — | ns |
| 44e | SCx Valid to BCLK (Setup) | 10 / — | 10 / — | 11 / — | ns |
| 45 | BCLK to Address SIZx, TTx, R/W, SCx Invalid (Hold) | 2 / — | 2 / — | 2 / — | ns |
| 46 | TS Valid to BCLK (Setup) | 5 / — | 5 / — | 9 / — | ns |
| 47 | BCLK to TS Invalid (Hold) | 2 / — | 2 / — | 2 / — | ns |
| 49 | BCLK to BB High Impedance (Processor Assumes Bus Mastership) | — / 9 | — / 9 | — / 9 | ns |

Notes printed under those tables:

- **&ast;** Output timing is specified for a valid signal measured at the pin. Timing is specified driving an unterminated 30-Ω transmission line with a length characterized by a 2.5-ns one-way propagation delay. Buffer output impedance is typically 30 Ω; the buffer specifications include approximately 5 ns for the signal to propagate the length of the transmission line and back. *(output table: applies to the whole table)*
- **&ast;** Not on the MC68EC040V. *(input table: applies to the MDIS signal in 41c and 42)*

The figure is generated by `make-figure-svg.py`; this page by `make-figure-pages.py`.
