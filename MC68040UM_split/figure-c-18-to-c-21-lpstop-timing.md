# Figures C-18 to C-21. LPSTOP Timing — MC68040V and MC68EC040V

The 3.3 V parts add a low-power stop mode, and Appendix C draws four timing figures for
entering and leaving it (PDF pages 425–427). They are **not redrawn**: they break single
rows with "time passes" marks, write bus values inside the waveforms (`$FFFFFFFE`,
`DATA`) and annotate spans in clocks ("124 CLOCKS"), none of which the drawing engine
used for the other figures can show without misrepresenting them. Open the source pages
alongside this one.

Two of the four use the ordinary bus specifications; the other two use six that exist only
for these parts and are numbered with letters - W and A in the output table, B, D, V and Z
in the input table. Each cell is *minimum / maximum*, as printed, from
[`ac-electrical-specifications.csv`](ac-electrical-specifications.csv). These two tables
are headed PRELIMINARY in the source.

## Figure C-18. Going into LPSTOP with Arbitration

PDF page 425.

Output AC timing:

| Spec | Characteristic | 0–16.67 MHz | 25 MHz | 33 MHz | Unit |
|---|---|--:|--:|--:|---|
| 11 | BCLK to Address, CIOUT, LOCK, LOCKE, PSTx, R/W, SIZx, TLNx, TMx, TTx, UPAx Valid | 9 / 30 | 9 / 30 | 6.5 / 25 | ns |
| 12 | BCLK to Output Invalid (Output Hold) | 9 / — | 9 / — | 6.5 / — | ns |
| 18 | BCLK to Data-Out Valid | 9 / 32 | 9 / 32 | 6.5 / 27 | ns |
| 19 | BCLK to Data-Out Invalid (Output Hold) | 9 / — | 9 / — | 6.5 / — | ns |
| 38 | BCLK to Address, CIOUT, LOCK, LOCKE , R/W, SIZx, TS, TLNx, TMx, TTx, UPAx High Impedance | 9 / 18 | 9 / 18 | 6.5 / 15 | ns |
| 39 | BCLK to BB, TA, TIP High Impedance | 19 / 28 | 19 / 28 | 14 / 25 | ns |

Input AC timing:

| Spec | Characteristic | 0–16.67 MHz | 25 MHz | 33 MHz | Unit |
|---|---|--:|--:|--:|---|
| 22a | TA Valid to BCLK (Setup) | 10 / — | 10 / — | 10 / — | ns |
| 23 | BCLK to TA, TEA, TCI, TBI Invalid (Hold) | 2 / — | 2 / — | 2 / — | ns |
| 42 | BCLK to BB, BG, CDIS, MDIS*, IPLx Invalid (Hold) | 2 / — | 2 / — | 2 / — | ns |

Notes printed under those tables:

- **&ast;** Output timing is specified for a valid signal measured at the pin. Timing is specified driving an unterminated 30-Ω transmission line with a length characterized by a 2.5-ns one-way propagation delay. Buffer output impedance is typically 30 Ω; the buffer specifications include approximately 5 ns for the signal to propagate the length of the transmission line and back. *(output table: applies to the whole table)*
- **&ast;** Not on the MC68EC040V. *(input table: applies to the MDIS signal in 41c and 42)*

## Figure C-19. LPSTOP no Arbitration, CPU is Master

PDF page 426.

Output AC timing:

| Spec | Characteristic | 0–16.67 MHz | 25 MHz | 33 MHz | Unit |
|---|---|--:|--:|--:|---|
| 11 | BCLK to Address, CIOUT, LOCK, LOCKE, PSTx, R/W, SIZx, TLNx, TMx, TTx, UPAx Valid | 9 / 30 | 9 / 30 | 6.5 / 25 | ns |
| 12 | BCLK to Output Invalid (Output Hold) | 9 / — | 9 / — | 6.5 / — | ns |
| 18 | BCLK to Data-Out Valid | 9 / 32 | 9 / 32 | 6.5 / 27 | ns |
| 19 | BCLK to Data-Out Invalid (Output Hold) | 9 / — | 9 / — | 6.5 / — | ns |

Input AC timing:

| Spec | Characteristic | 0–16.67 MHz | 25 MHz | 33 MHz | Unit |
|---|---|--:|--:|--:|---|
| 22a | TA Valid to BCLK (Setup) | 10 / — | 10 / — | 10 / — | ns |
| 23 | BCLK to TA, TEA, TCI, TBI Invalid (Hold) | 2 / — | 2 / — | 2 / — | ns |

Notes printed under those tables:

- **&ast;** Output timing is specified for a valid signal measured at the pin. Timing is specified driving an unterminated 30-Ω transmission line with a length characterized by a 2.5-ns one-way propagation delay. Buffer output impedance is typically 30 Ω; the buffer specifications include approximately 5 ns for the signal to propagate the length of the transmission line and back. *(output table: applies to the whole table)*

## Figure C-20. Exiting LPSTOP with Interrupt

PDF page 427.

Output AC timing:

| Spec | Characteristic | 0–16.67 MHz | 25 MHz | 33 MHz | Unit |
|---|---|--:|--:|--:|---|
| A | IPLx to SCD invalid | 8 / 100 | 8 / 100 | 8 / 100 | ns |

Input AC timing:

| Spec | Characteristic | 0–16.67 MHz | 25 MHz | 33 MHz | Unit |
|---|---|--:|--:|--:|---|
| B | LFO change to valid IPLx, RSTI (setup) | 5 / — | 5 / — | 5 / — | ns |
| D | IPEND valid to IPLx invalid (Hold) | 0 / — | 0 / — | 0 / — | ns |
| Z | IPLx, RSTI valid to LFO change (Hold) | 500 / — | 500 / — | 500 / — | ns |

Notes printed under those tables:

- **&ast;** Output timing is specified for a valid signal measured at the pin. Timing is specified driving an unterminated 30-Ω transmission line with a length characterized by a 2.5-ns one-way propagation delay. Buffer output impedance is typically 30 Ω; the buffer specifications include approximately 5 ns for the signal to propagate the length of the transmission line and back. *(output table: applies to the whole table)*

## Figure C-21. Exiting of LPSTOP with RESET

PDF page 427.

Output AC timing:

| Spec | Characteristic | 0–16.67 MHz | 25 MHz | 33 MHz | Unit |
|---|---|--:|--:|--:|---|
| W | RSTI active to SCD inactive. | 8 / 100 | 8 / 100 | 8 / 100 | ns |

Input AC timing:

| Spec | Characteristic | 0–16.67 MHz | 25 MHz | 33 MHz | Unit |
|---|---|--:|--:|--:|---|
| B | LFO change to valid IPLx, RSTI (setup) | 5 / — | 5 / — | 5 / — | ns |
| V | RSTI pulse width, leaving LPSTOP mode | 10 / — | 10 / — | 10 / — | ns |
| Z | IPLx, RSTI valid to LFO change (Hold) | 500 / — | 500 / — | 500 / — | ns |

Notes printed under those tables:

- **&ast;** Output timing is specified for a valid signal measured at the pin. Timing is specified driving an unterminated 30-Ω transmission line with a length characterized by a 2.5-ns one-way propagation delay. Buffer output impedance is typically 30 Ω; the buffer specifications include approximately 5 ns for the signal to propagate the length of the transmission line and back. *(output table: applies to the whole table)*
