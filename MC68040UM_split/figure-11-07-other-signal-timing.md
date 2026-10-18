# Figure 11-7. Other Signal Timing

M68040 User's Manual. The source draws this figure as Figure 11-7 (PDF page 339, MC68040), Figure A-9 (PDF page 376, MC68LC040), Figure B-12 (PDF page 395, MC68EC040), Figure C-17 (PDF page 424, MC68040V/MC68EC040V).

![Figure 11-7](figure-11-07-other-signal-timing.svg)

The horizontal axis is time, measured from BCLK: BCLK rises at each grid line it crosses going up. The source places everything schematically - nothing is to scale - so read the ordering and what each callout measures from the drawing, and the numbers from the tables below.

The source breaks RSTO and RSTI with a "time passes" mark. The drawing engine's break runs the full height of a figure, which would claim every signal breaks, so it is left off. Specifications 53 and 54 - mode select setup and hold around RSTI - exist only for the MC68040; the appendices' versions of this figure do not mark them and their tables do not have them.

## Specifications marked on this figure

Each cell is *minimum / maximum*, as printed; an em dash is the manual's own "not specified". A part missing from a section below has no such table. Every limit comes from [`ac-electrical-specifications.csv`](ac-electrical-specifications.csv).

### MC68040

Output AC timing:

| Spec | Characteristic | 25 MHz large | 25 MHz small | 33 MHz large | 33 MHz small | 40 MHz large | 40 MHz small | Unit |
|---|---|--:|--:|--:|--:|--:|--:|---|
| 12 | BCLK to Output Invalid (Output Hold) | 9 / — | 9 / — | 6.50 / — | 6.50 / — | 5.25 / — | 5.25 / — | ns |
| 50 | BCLK to IPEND, PSTx, RSTO Valid | 9 / 21 | 9 / 30 | 6.50 / 18 | 6.50 / 25 | 5.25 / 17 | 5.25 / 24 | ns |

Input AC timing:

| Spec | Characteristic | 25 MHz | 33 MHz | 40 MHz | Unit |
|---|---|--:|--:|--:|---|
| 41c | CDIS, MDIS Valid to BCLK (Setup) | 10 / — | 8 / — | 8 / — | ns |
| 41d | IPLx Valid to BCLK (Setup) | 4 / — | 3 / — | 3 / — | ns |
| 42 | BCLK to BB, BG, CDIS, IPLx, MDIS Invalid (Hold) | 2 / — | 2 / — | 2 / — | ns |
| 51 | RSTI Valid to BCLK | 5 / — | 4 / — | 4 / — | ns |
| 52 | BCLK to RSTI Invalid | 2 / — | 2 / — | 2 / — | ns |
| 53 | Mode Select Setup to RSTI Negated | 20 / — | 20 / — | 20 / — | ns |
| 54 | RSTI Negated to Mode Selects Invalid | 2 / — | 2 / — | 2 / — | ns |

Notes printed under those tables:

- **1** Output timing is specified for a valid signal measured at the pin. Large buffer timing is specified driving a 50 Ω transmission line with a length characterized by a 2.5-ns one-way propagation delay, terminated through 50 Ω to 2.5 V. Large buffer output impedance is 4–12 Ω, resulting in incident wave switching for this environment. All large buffer outputs must be terminated to guarantee operation. *(output table: applies to the large-buffer columns)*
- **2** Small buffer timing is specified driving an unterminated 30Ω transmission line with a length characterized by a 2.5 ns one-way propagation delay. Small buffer output impedance is typically 30 Ω; the small buffer specifications include approximately 5 ns for the signal to propagate the length of the transmission line and back. *(output table: applies to the small-buffer columns)*

### MC68LC040

Output AC timing:

| Spec | Characteristic | 20 MHz | 25 MHz | 33 MHz | 40 MHz | Unit |
|---|---|--:|--:|--:|--:|---|
| 12 | BCLK to Output Invalid (Output Hold) | 11.5 / — | 9 / — | 6.5 / — | 5.25 / — | nS |
| 50 | BCLK to IPEND, PSTx, RSTO Valid | 11.5 / 35 | 9 / 30 | 6.5 / 25 | 5.25 / 24 | nS |

Input AC timing:

| Spec | Characteristic | 20 MHz | 25 MHz | 33 MHz | 40 MHz | Unit |
|---|---|--:|--:|--:|--:|---|
| 41c | CDIS, MDIS Valid to BCLK (Setup) | 12.5 / — | 10 / — | 8 / — | 8 / — | nS |
| 41d | IPLÅ Valid to BCLK (Setup) | 5 / — | 4 / — | 3 / — | 3 / — | nS |
| 42 | BCLK to BB, BG, CDIS, MDIS, IPLÅ Invalid (Hold) | 2.5 / — | 2 / — | 2 / — | 2 / — | nS |
| 51 | RSTI Valid to BCLK | 6 / — | 5 / — | 4 / — | 4 / — | nS |
| 52 | BCLK to RSTI Invalid | 2.5 / — | 2 / — | 2 / — | 2 / — | nS |

Notes printed under those tables:

- **&ast;** Output timing is specified for a valid signal measured at the pin.Timing is specified driving an unterminated 30-Ω transmission line with a length characterized by a 2.5-nS one-way propagation delay. Buffer output impedance is typically 30 Ω; the buffer specifications include approximately 5 nS for the signal to propagate the length of the transmission line and back. *(output table: applies to the whole table)*

### MC68EC040

Output AC timing:

| Spec | Characteristic | 20 MHz | 25 MHz | 33 MHz | 40 MHz | Unit |
|---|---|--:|--:|--:|--:|---|
| 12 | BCLK to Output Invalid (Output Hold) | 11.5 / — | 9 / — | 6.5 / — | 5.25 / — | nS |
| 50 | BCLK to IPEND, PSTx, RSTO Valid | 11.5 / 35 | 9 / 30 | 6.5 / 25 | 5.25 / 24 | nS |

Input AC timing:

| Spec | Characteristic | 20 MHz | 25 MHz | 33 MHz | 40 MHz | Unit |
|---|---|--:|--:|--:|--:|---|
| 41c | CDIS Valid to BCLK (Setup) | 12.5 / — | 10 / — | 8 / — | 8 / — | nS |
| 41d | IPLÅ Valid to BCLK (Setup) | 5 / — | 4 / — | 3 / — | 3 / — | nS |
| 42 | BCLK to BB, BG, CDIS, IPLÅ In- valid (Hold) | 2.5 / — | 2 / — | 2 / — | 2 / — | nS |
| 51 | RSTI Valid to BCLK | 6 / — | 5 / — | 4 / — | 4 / — | nS |
| 52 | BCLK to RSTI Invalid | 2.5 / — | 2 / — | 2 / — | 2 / — | nS |

Notes printed under those tables:

- **&ast;** Output timing is specified for a valid signal measured at the pin.Timing is specified driving an unterminated 30-Ω transmission line with a length characterized by a 2.5-nS one-way propagation delay. Buffer output impedance is typically 30 Ω; the buffer specifications include approximately 5 nS for the signal to propagate the length of the transmission line and back. *(output table: applies to the whole table)*

### MC68040V/MC68EC040V

Output AC timing:

| Spec | Characteristic | 0–16.67 MHz | 25 MHz | 33 MHz | Unit |
|---|---|--:|--:|--:|---|
| 12 | BCLK to Output Invalid (Output Hold) | 9 / — | 9 / — | 6.5 / — | ns |
| 50 | BCLK to IPEND, PSTx, RSTO Valid | 9 / 30 | 9 / 30 | 6.5 / 25 | ns |

Input AC timing:

| Spec | Characteristic | 0–16.67 MHz | 25 MHz | 33 MHz | Unit |
|---|---|--:|--:|--:|---|
| 41c | CDIS, MDIS* Valid to BCLK (Setup) | 10 / — | 10 / — | 8 / — | ns |
| 41d | IPLx Valid to BCLK (Setup) | 4 / — | 4 / — | 3 / — | ns |
| 42 | BCLK to BB, BG, CDIS, MDIS*, IPLx Invalid (Hold) | 2 / — | 2 / — | 2 / — | ns |
| 51 | RSTI Valid to BCLK | 5 / — | 5 / — | 4 / — | ns |
| 52 | BCLK to RSTI Invalid | 2 / — | 2 / — | 2 / — | ns |

Notes printed under those tables:

- **&ast;** Output timing is specified for a valid signal measured at the pin. Timing is specified driving an unterminated 30-Ω transmission line with a length characterized by a 2.5-ns one-way propagation delay. Buffer output impedance is typically 30 Ω; the buffer specifications include approximately 5 ns for the signal to propagate the length of the transmission line and back. *(output table: applies to the whole table)*
- **&ast;** Not on the MC68EC040V. *(input table: applies to the MDIS signal in 41c and 42)*

The figure is generated by `make-figure-svg.py`; this page by `make-figure-pages.py`.
