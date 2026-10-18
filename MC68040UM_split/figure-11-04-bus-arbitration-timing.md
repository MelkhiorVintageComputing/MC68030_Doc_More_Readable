# Figure 11-4. Bus Arbitration Timing

M68040 User's Manual. The source draws this figure as Figure 11-4 (PDF page 336, MC68040), Figure A-6 (PDF page 373, MC68LC040), Figure B-9 (PDF page 393, MC68EC040), Figure C-14 (PDF page 421, MC68040V/MC68EC040V).

![Figure 11-4](figure-11-04-bus-arbitration-timing.svg)

The horizontal axis is time, measured from BCLK: BCLK rises at each grid line it crosses going up. The source places everything schematically - nothing is to scale - so read the ordering and what each callout measures from the drawing, and the numbers from the tables below.

Once the processor takes the bus back, the source draws LOCK and LOCKE as two rails - driven, at either level. The drawing engine can show that only on a bus row, so here they are drawn driven high.

## Specifications marked on this figure

Each cell is *minimum / maximum*, as printed; an em dash is the manual's own "not specified". A part missing from a section below has no such table. Every limit comes from [`ac-electrical-specifications.csv`](ac-electrical-specifications.csv).

### MC68040

Output AC timing:

| Spec | Characteristic | 25 MHz large | 25 MHz small | 33 MHz large | 33 MHz small | 40 MHz large | 40 MHz small | Unit |
|---|---|--:|--:|--:|--:|--:|--:|---|
| 11<sup>3</sup> | BCLK to Address CIOUT, LOCK, LOCKE, R/W, SIZx, TLN, TMx, TTx, UPAx Valid | 9 / 21 | 9 / 30 | 6.50 / 18 | 6.50 / 25 | 5.25 / 16 | 5.25 / 24 | ns |
| 12 | BCLK to Output Invalid (Output Hold) | 9 / — | 9 / — | 6.50 / — | 6.50 / — | 5.25 / — | 5.25 / — | ns |
| 13 | BCLK to TS Valid | 9 / 21 | 9 / 30 | 6.50 / 18 | 6.50 / 25 | 5.25 / 16 | 5.25 / 24 | ns |
| 14 | BCLK to TIP Valid | 9 / 21 | 9 / 30 | 6.50 / 18 | 6.50 / 25 | 5.25 / 17 | 5.25 / 24 | ns |
| 20<sup>3,4</sup> | BCLK to Output Low Impedance | 9 / — | 9 / — | 6.50 / — | 6.50 / — | 5.25 / — | 5.25 / — | ns |
| 21<sup>5</sup> | BCLK to Data-Out High Impedance | 9 / 20 | 9 / 20 | 6.50 / 17 | 6.50 / 17 | 5.25 / 16 | 5.25 / 16 | ns |
| 38<sup>3</sup> | BCLK to Address, CIOUT, LOCK, LOCKE, R/W, SIZx, TS, TLNx, TMx, TTx, UPAx High Impedance | 9 / 18 | 9 / 18 | 6.50 / 15 | 6.50 / 15 | 5.25 / 14 | 5.25 / 14 | ns |
| 39 | BCLK to BB, TA, TIP High Impedance | 19 / 28 | 19 / 28 | 14 / 23 | 14 / 23 | 11.5 / 22 | 11.5 / 22 | ns |
| 40 | BCLK to BR, BB Valid | 9 / 21 | 9 / 30 | 6.50 / 18 | 6.50 / 25 | 5.25 / 16 | 5.25 / 24 | ns |
| 43 | BCLK to MI Valid | 9 / 21 | 9 / 30 | 6.50 / 18 | 6.50 / 25 | 5.25 / 17 | 5.25 / 24 | ns |

Input AC timing:

| Spec | Characteristic | 25 MHz | 33 MHz | 40 MHz | Unit |
|---|---|--:|--:|--:|---|
| 41b | BG Valid to BCLK (Setup) | 8 / — | 7 / — | 7 / — | ns |
| 42 | BCLK to BB, BG, CDIS, IPLx, MDIS Invalid (Hold) | 2 / — | 2 / — | 2 / — | ns |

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
| 11 | BCLK to Address, CIOUT, LOCK, LOCKE, PSTx,R/W,SIZx, TLNx,TMx, TTx, UPAx Valid | 11.5 / 35 | 9 / 30 | 6.5 / 25 | 5.25 / 24 | nS |
| 12 | BCLK to Output Invalid (Output Hold) | 11.5 / — | 9 / — | 6.5 / — | 5.25 / — | nS |
| 13 | BCLK to TS Valid | 11.5 / 35 | 9 / 30 | 6.5 / 25 | 5.25 / 24 | nS |
| 14 | BCLK to TIP Valid | 11.5 / 35 | 9 / 30 | 6.5 / 25 | 5.25 / 24 | nS |
| 20 | BCLK to Output Low Impedance | 11.5 / — | 9 / — | 6.5 / — | 5.25 / — | nS |
| 21 | BCLK to Data-Out High Impedance | 11.5 / 25 | 9 / 20 | 6.5 / 17 | 5.25 / 16 | nS |
| 38 | BCLK to Address, CIOUT, LOCK, LOCKE, R/W, SIZx, TS, TLNx, TMx, TTx, UPAx High Impedance | 11.5 / 23 | 9 / 18 | 6.5 / 15 | 5.25 / 14 | nS |
| 39 | BCLK to BB, TA, TIP High Impedance | 23 / 33 | 19 / 28 | 14 / 25 | 11.5 / 22 | nS |
| 40 | BCLK to BR, BB Valid | 11.5 / 35 | 9 / 30 | 6.5 / 23 | 5.25 / 14 | nS |
| 43 | BCLK to MI Valid | 11.5 / 35 | 9 / 30 | 6.5 / 25 | 5.25 / 24 | nS |

Input AC timing:

| Spec | Characteristic | 20 MHz | 25 MHz | 33 MHz | 40 MHz | Unit |
|---|---|--:|--:|--:|--:|---|
| 41b | BG Valid to BCLK (Setup) | 10 / — | 8 / — | 7 / — | 7 / — | nS |
| 42 | BCLK to BB, BG, CDIS, MDIS, IPLÅ Invalid (Hold) | 2.5 / — | 2 / — | 2 / — | 2 / — | nS |

Notes printed under those tables:

- **&ast;** Output timing is specified for a valid signal measured at the pin.Timing is specified driving an unterminated 30-Ω transmission line with a length characterized by a 2.5-nS one-way propagation delay. Buffer output impedance is typically 30 Ω; the buffer specifications include approximately 5 nS for the signal to propagate the length of the transmission line and back. *(output table: applies to the whole table)*

### MC68EC040

Output AC timing:

| Spec | Characteristic | 20 MHz | 25 MHz | 33 MHz | 40 MHz | Unit |
|---|---|--:|--:|--:|--:|---|
| 11 | BCLK to Address CIOUT, LOCK, LOCKE, R/W, SIZx, TLNx,TMx, TTx, UPAx Valid | 11.5 / 35 | 9 / 30 | 6.5 / 25 | 5.25 / 24 | nS |
| 12 | BCLK to Output Invalid (Output Hold) | 11.5 / — | 9 / — | 6.5 / — | 5.25 / — | nS |
| 13 | BCLK to TS Valid | 11.5 / 35 | 9 / 30 | 6.5 / 25 | 5.25 / 24 | nS |
| 14 | BCLK to TIP Valid | 11.5 / 35 | 9 / 30 | 6.5 / 25 | 5.25 / 24 | nS |
| 20 | BCLK to Output Low Impedance | 11.5 / — | 9 / — | 6.5 / — | 5.25 / — | nS |
| 21 | BCLK to Data-Out High Imped- ance | 11.5 / 25 | 9 / 20 | 6.5 / 17 | 5.25 / 16 | nS |
| 38 | BCLKtoAddress,CIOUT,LOCK, LOCKE, R/W, SIZx, TS, TLNx, TMx, TTx, UPAx High Impedance | 11.5 / 23 | 9 / 18 | 6.5 / 15 | 5.25 / 14 | nS |
| 39 | BCLK to BB, TA, TIP High Imped- ance | 23 / 33 | 19 / 28 | 14 / 25 | 11.5 / 22 | nS |
| 40 | BCLK to BR, BB Valid | 11.5 / 35 | 9 / 30 | 6.5 / 23 | 5.25 / 14 | nS |
| 43 | BCLK to MI Valid | 11.5 / 35 | 9 / 30 | 6.5 / 25 | 5.25 / 24 | nS |

Input AC timing:

| Spec | Characteristic | 20 MHz | 25 MHz | 33 MHz | 40 MHz | Unit |
|---|---|--:|--:|--:|--:|---|
| 41b | BG Valid to BCLK (Setup) | 10 / — | 8 / — | 7 / — | 7 / — | nS |
| 42 | BCLK to BB, BG, CDIS, IPLÅ In- valid (Hold) | 2.5 / — | 2 / — | 2 / — | 2 / — | nS |

Notes printed under those tables:

- **&ast;** Output timing is specified for a valid signal measured at the pin.Timing is specified driving an unterminated 30-Ω transmission line with a length characterized by a 2.5-nS one-way propagation delay. Buffer output impedance is typically 30 Ω; the buffer specifications include approximately 5 nS for the signal to propagate the length of the transmission line and back. *(output table: applies to the whole table)*

### MC68040V/MC68EC040V

Output AC timing:

| Spec | Characteristic | 0–16.67 MHz | 25 MHz | 33 MHz | Unit |
|---|---|--:|--:|--:|---|
| 11 | BCLK to Address, CIOUT, LOCK, LOCKE, PSTx, R/W, SIZx, TLNx, TMx, TTx, UPAx Valid | 9 / 30 | 9 / 30 | 6.5 / 25 | ns |
| 12 | BCLK to Output Invalid (Output Hold) | 9 / — | 9 / — | 6.5 / — | ns |
| 13 | BCLK to TS Valid | 9 / 30 | 9 / 30 | 6.5 / 25 | ns |
| 14 | BCLK to TIP Valid | 9 / 30 | 9 / 30 | 6.5 / 25 | ns |
| 20 | BCLK to Output Low Impedance | 9 / — | 9 / — | 6.5 / — | ns |
| 21 | BCLK to Data-Out High Impedance | 9 / 20 | 9 / 20 | 6.5 / 17 | ns |
| 38 | BCLK to Address, CIOUT, LOCK, LOCKE , R/W, SIZx, TS, TLNx, TMx, TTx, UPAx High Impedance | 9 / 18 | 9 / 18 | 6.5 / 15 | ns |
| 39 | BCLK to BB, TA, TIP High Impedance | 19 / 28 | 19 / 28 | 14 / 25 | ns |
| 40 | BCLK to BR, BB Valid | 9 / 30 | 9 / 30 | 6.5 / 23 | ns |
| 43 | BCLK to MI Valid | 9 / 30 | 9 / 30 | 6.5 / 25 | ns |

Input AC timing:

| Spec | Characteristic | 0–16.67 MHz | 25 MHz | 33 MHz | Unit |
|---|---|--:|--:|--:|---|
| 41b | BG Valid to BCLK (Setup) | 8 / — | 8 / — | 7 / — | ns |
| 42 | BCLK to BB, BG, CDIS, MDIS*, IPLx Invalid (Hold) | 2 / — | 2 / — | 2 / — | ns |

Notes printed under those tables:

- **&ast;** Output timing is specified for a valid signal measured at the pin. Timing is specified driving an unterminated 30-Ω transmission line with a length characterized by a 2.5-ns one-way propagation delay. Buffer output impedance is typically 30 Ω; the buffer specifications include approximately 5 ns for the signal to propagate the length of the transmission line and back. *(output table: applies to the whole table)*
- **&ast;** Not on the MC68EC040V. *(input table: applies to the MDIS signal in 41c and 42)*

The figure is generated by `make-figure-svg.py`; this page by `make-figure-pages.py`.
