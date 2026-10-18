# Figure 11-6. Snoop Miss Timing

M68040 User's Manual. The source draws this figure as Figure 11-6 (PDF page 338, MC68040), Figure A-8 (PDF page 375, MC68LC040), Figure B-11 (PDF page 395, MC68EC040), Figure C-16 (PDF page 423, MC68040V/MC68EC040V).

![Figure 11-6](figure-11-06-snoop-miss-timing.svg)

The horizontal axis is time, measured from BCLK: BCLK rises at each grid line it crosses going up. The source places everything schematically - nothing is to scale - so read the ordering and what each callout measures from the drawing, and the numbers from the tables below.

The figure labels the setup time of TA, TEA and TBI together as 22; the tables split it into 22a, 22b and 22d. The source writes "SNOOP" inside the SC1, SC0 waveform.

## Specifications marked on this figure

Each cell is *minimum / maximum*, as printed; an em dash is the manual's own "not specified". A part missing from a section below has no such table. Every limit comes from [`ac-electrical-specifications.csv`](ac-electrical-specifications.csv).

### MC68040

Output AC timing:

| Spec | Characteristic | 25 MHz large | 25 MHz small | 33 MHz large | 33 MHz small | 40 MHz large | 40 MHz small | Unit |
|---|---|--:|--:|--:|--:|--:|--:|---|
| 12 | BCLK to Output Invalid (Output Hold) | 9 / — | 9 / — | 6.50 / — | 6.50 / — | 5.25 / — | 5.25 / — | ns |
| 43 | BCLK to MI Valid | 9 / 21 | 9 / 30 | 6.50 / 18 | 6.50 / 25 | 5.25 / 17 | 5.25 / 24 | ns |

Input AC timing:

| Spec | Characteristic | 25 MHz | 33 MHz | 40 MHz | Unit |
|---|---|--:|--:|--:|---|
| 22a | TA Valid to BCLK (Setup) | 10 / — | 10 / — | 8 / — | ns |
| 22b | TEA Valid to BCLK (Setup) | 10 / — | 10 / — | 9 / — | ns |
| 22d | TBI Valid to BCLK (Setup) | 11 / — | 10 / — | 9 / — | ns |
| 23 | BCLK to TA, TEA, TCI, TBI Invalid (Hold) | 2 / — | 2 / — | 2 / — | ns |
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

Notes printed under those tables:

- **1** Output timing is specified for a valid signal measured at the pin. Large buffer timing is specified driving a 50 Ω transmission line with a length characterized by a 2.5-ns one-way propagation delay, terminated through 50 Ω to 2.5 V. Large buffer output impedance is 4–12 Ω, resulting in incident wave switching for this environment. All large buffer outputs must be terminated to guarantee operation. *(output table: applies to the large-buffer columns)*
- **2** Small buffer timing is specified driving an unterminated 30Ω transmission line with a length characterized by a 2.5 ns one-way propagation delay. Small buffer output impedance is typically 30 Ω; the small buffer specifications include approximately 5 ns for the signal to propagate the length of the transmission line and back. *(output table: applies to the small-buffer columns)*

### MC68LC040

Output AC timing:

| Spec | Characteristic | 20 MHz | 25 MHz | 33 MHz | 40 MHz | Unit |
|---|---|--:|--:|--:|--:|---|
| 12 | BCLK to Output Invalid (Output Hold) | 11.5 / — | 9 / — | 6.5 / — | 5.25 / — | nS |
| 43 | BCLK to MI Valid | 11.5 / 35 | 9 / 30 | 6.5 / 25 | 5.25 / 24 | nS |

Input AC timing:

| Spec | Characteristic | 20 MHz | 25 MHz | 33 MHz | 40 MHz | Unit |
|---|---|--:|--:|--:|--:|---|
| 22a | TA Valid to BCLK (Setup) | 12.5 / — | 10 / — | 10 / — | 8 / — | nS |
| 22b | TEA Valid to BCLK (Setup) | 12.5 / — | 10 / — | 10 / — | 9 / — | nS |
| 22d | TBI Valid to BCLK (Setup) | 14 / — | 11 / — | 10 / — | 9 / — | nS |
| 23 | BCLK to TA, TEA, TCI, TBI Invalid (Hold) | 2.5 / — | 2 / — | 2 / — | 2 / — | nS |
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

Notes printed under those tables:

- **&ast;** Output timing is specified for a valid signal measured at the pin.Timing is specified driving an unterminated 30-Ω transmission line with a length characterized by a 2.5-nS one-way propagation delay. Buffer output impedance is typically 30 Ω; the buffer specifications include approximately 5 nS for the signal to propagate the length of the transmission line and back. *(output table: applies to the whole table)*

### MC68EC040

Output AC timing:

| Spec | Characteristic | 20 MHz | 25 MHz | 33 MHz | 40 MHz | Unit |
|---|---|--:|--:|--:|--:|---|
| 12 | BCLK to Output Invalid (Output Hold) | 11.5 / — | 9 / — | 6.5 / — | 5.25 / — | nS |
| 43 | BCLK to MI Valid | 11.5 / 35 | 9 / 30 | 6.5 / 25 | 5.25 / 24 | nS |

Input AC timing:

| Spec | Characteristic | 20 MHz | 25 MHz | 33 MHz | 40 MHz | Unit |
|---|---|--:|--:|--:|--:|---|
| 22a | TA Valid to BCLK (Setup) | 12.5 / — | 10 / — | 10 / — | 8 / — | nS |
| 22b | TEA Valid to BCLK (Setup) | 12.5 / — | 10 / — | 10 / — | 9 / — | nS |
| 22d | TBI Valid to BCLK (Setup) | 14 / — | 11 / — | 10 / — | 9 / — | nS |
| 23 | BCLK to TA, TEA, TCI, TBI In- valid (Hold) | 2.5 / — | 2 / — | 2 / — | 2 / — | nS |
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

Notes printed under those tables:

- **&ast;** Output timing is specified for a valid signal measured at the pin.Timing is specified driving an unterminated 30-Ω transmission line with a length characterized by a 2.5-nS one-way propagation delay. Buffer output impedance is typically 30 Ω; the buffer specifications include approximately 5 nS for the signal to propagate the length of the transmission line and back. *(output table: applies to the whole table)*

### MC68040V/MC68EC040V

Output AC timing:

| Spec | Characteristic | 0–16.67 MHz | 25 MHz | 33 MHz | Unit |
|---|---|--:|--:|--:|---|
| 12 | BCLK to Output Invalid (Output Hold) | 9 / — | 9 / — | 6.5 / — | ns |
| 43 | BCLK to MI Valid | 9 / 30 | 9 / 30 | 6.5 / 25 | ns |

Input AC timing:

| Spec | Characteristic | 0–16.67 MHz | 25 MHz | 33 MHz | Unit |
|---|---|--:|--:|--:|---|
| 22a | TA Valid to BCLK (Setup) | 10 / — | 10 / — | 10 / — | ns |
| 22b | TEA Valid to BCLK (Setup) | 10 / — | 10 / — | 10 / — | ns |
| 22d | TBI Valid to BCLK (Setup) | 11 / — | 11 / — | 10 / — | ns |
| 23 | BCLK to TA, TEA, TCI, TBI Invalid (Hold) | 2 / — | 2 / — | 2 / — | ns |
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

Notes printed under those tables:

- **&ast;** Output timing is specified for a valid signal measured at the pin. Timing is specified driving an unterminated 30-Ω transmission line with a length characterized by a 2.5-ns one-way propagation delay. Buffer output impedance is typically 30 Ω; the buffer specifications include approximately 5 ns for the signal to propagate the length of the transmission line and back. *(output table: applies to the whole table)*
- **&ast;** Not on the MC68EC040V. *(input table: applies to the MDIS signal in 41c and 42)*

The figure is generated by `make-figure-svg.py`; this page by `make-figure-pages.py`.
