# M68040 family — pin assignments by package

Section 12.2 of the M68040 user's manual (PDF pages 352–358, printed pages 12-2 to
12-8) draws the pin assignment of every package — four pin grid arrays and three
184-pin quad flat packs, seven drawings for five parts. This puts them side by side: one
row per signal, one column per part and package, and in each cell the pin that carries
the signal.

**An empty cell (—) means the package has no such pin.** That is different from `NC`, a
pin the package has and leaves unconnected. `VCC` and `GND` occupy dozens of pins each;
the main table counts them, and [Power and ground](#power-and-ground) lists them.

**The drawings are taken as printed, and one of the addendum's corrections is already
in them:** pin S6 of the grid arrays (pin 10 of the quad flat packs) is drawn as `MDIS`
— `JS1` on the MC68EC040 and MC68EC040V — and that is how it appears here. It is the
power-pin tables under the drawings that list it as ground, wrongly; see
[below](#what-the-drawings-show).

Signals marked † are active low: the drawings set an overbar over them. `R/W` ‡ has its
overbar over the W alone — high for read, low for write. The CSV's `active_low` column
says the same: `yes`, `no` or `W only`.

The same data is in [`pin-assignments.csv`](pin-assignments.csv), with the package
columns described in [`pin-assignment-packages.csv`](pin-assignment-packages.csv). All
three are written by [`make-pin-assignments.py`](make-pin-assignments.py).

## The packages

| Column | Part | Package | Paragraph | Page (printed / PDF) | Pins |
|---|---|---|---|---|--:|
| `pga_mc68040` | MC68040 | 179-pin PGA (RC) | 12.2.1 | 12-2 / 352 | 179 |
| `pga_mc68lc040` | MC68LC040 | 179-pin PGA (RC) | 12.2.2 | 12-3 / 353 | 179 |
| `pga_mc68ec040` | MC68EC040 | 179-pin PGA (RC) | 12.2.3 | 12-4 / 354 | 179 |
| `pga_mc68040v` | MC68040V | 182-pin PGA (RC) | 12.2.4 | 12-5 / 355 | 182 |
| `pga_mc68ec040v` | MC68EC040V | 182-pin PGA (RC) | 12.2.4 | 12-5 / 355 | 182 |
| `qfp_mc68lc040` | MC68LC040 | 184-pin QFP (FE) | 12.2.5 | 12-6 / 356 | 184 |
| `qfp_mc68ec040` | MC68EC040 | 184-pin QFP (FE) | 12.2.6 | 12-7 / 357 | 184 |
| `qfp_mc68040v` | MC68040V | 184-pin QFP (FE) | 12.2.7 | 12-8 / 358 | 184 |
| `qfp_mc68ec040v` | MC68EC040V | 184-pin QFP (FE) | 12.2.7 | 12-8 / 358 | 184 |

## Pins by signal

| Signal | `pga_mc68040` | `pga_mc68lc040` | `pga_mc68ec040` | `pga_mc68040v` | `pga_mc68ec040v` | `qfp_mc68lc040` | `qfp_mc68ec040` | `qfp_mc68040v` | `qfp_mc68ec040v` |
|---|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| `A0` | L18 | L18 | L18 | L18 | L18 | 70 | 70 | 70 | 70 |
| `A1` | K18 | K18 | K18 | K18 | K18 | 71 | 71 | 71 | 71 |
| `A2` | J17 | J17 | J17 | J17 | J17 | 73 | 73 | 73 | 73 |
| `A3` | J18 | J18 | J18 | J18 | J18 | 74 | 74 | 74 | 74 |
| `A4` | H18 | H18 | H18 | H18 | H18 | 76 | 76 | 76 | 76 |
| `A5` | G18 | G18 | G18 | G18 | G18 | 77 | 77 | 77 | 77 |
| `A6` | G16 | G16 | G16 | G16 | G16 | 79 | 79 | 79 | 79 |
| `A7` | F18 | F18 | F18 | F18 | F18 | 80 | 80 | 80 | 80 |
| `A8` | E18 | E18 | E18 | E18 | E18 | 82 | 82 | 82 | 82 |
| `A9` | F16 | F16 | F16 | F16 | F16 | 83 | 83 | 83 | 83 |
| `A10` | P1 | P1 | P1 | P1 | P1 | 173 | 173 | 173 | 173 |
| `A11` | N3 | N3 | N3 | N3 | N3 | 172 | 172 | 172 | 172 |
| `A12` | N1 | N1 | N1 | N1 | N1 | 170 | 170 | 170 | 170 |
| `A13` | M1 | M1 | M1 | M1 | M1 | 169 | 169 | 169 | 169 |
| `A14` | L1 | L1 | L1 | L1 | L1 | 167 | 167 | 167 | 167 |
| `A15` | K1 | K1 | K1 | K1 | K1 | 166 | 166 | 166 | 166 |
| `A16` | K2 | K2 | K2 | K2 | K2 | 164 | 164 | 164 | 164 |
| `A17` | J1 | J1 | J1 | J1 | J1 | 163 | 163 | 163 | 163 |
| `A18` | H1 | H1 | H1 | H1 | H1 | 160 | 160 | 160 | 160 |
| `A19` | J2 | J2 | J2 | J2 | J2 | 159 | 159 | 159 | 159 |
| `A20` | G1 | G1 | G1 | G1 | G1 | 157 | 157 | 157 | 157 |
| `A21` | F1 | F1 | F1 | F1 | F1 | 156 | 156 | 156 | 156 |
| `A22` | E1 | E1 | E1 | E1 | E1 | 154 | 154 | 154 | 154 |
| `A23` | G3 | G3 | G3 | G3 | G3 | 153 | 153 | 153 | 153 |
| `A24` | D1 | D1 | D1 | D1 | D1 | 151 | 151 | 151 | 151 |
| `A25` | F3 | F3 | F3 | F3 | F3 | 150 | 150 | 150 | 150 |
| `A26` | E2 | E2 | E2 | E2 | E2 | 148 | 148 | 148 | 148 |
| `A27` | C1 | C1 | C1 | C1 | C1 | 147 | 147 | 147 | 147 |
| `A28` | E3 | E3 | E3 | E3 | E3 | 145 | 145 | 145 | 145 |
| `A29` | B1 | B1 | B1 | B1 | B1 | 144 | 144 | 144 | 144 |
| `A30` | D3 | D3 | D3 | D3 | D3 | 142 | 142 | 142 | 142 |
| `A31` | A1 | A1 | A1 | A1 | A1 | 141 | 141 | 141 | 141 |
| `D0` | C3 | C3 | C3 | C3 | C3 | 138 | 138 | 138 | 138 |
| `D1` | B3 | B3 | B3 | B3 | B3 | 137 | 137 | 137 | 137 |
| `D2` | C4 | C4 | C4 | C4 | C4 | 134 | 134 | 134 | 134 |
| `D3` | A2 | A2 | A2 | A2 | A2 | 133 | 133 | 133 | 133 |
| `D4` | A3 | A3 | A3 | A3 | A3 | 131 | 131 | 131 | 131 |
| `D5` | A4 | A4 | A4 | A4 | A4 | 129 | 129 | 129 | 129 |
| `D6` | A5 | A5 | A5 | A5 | A5 | 127 | 127 | 127 | 127 |
| `D7` | A6 | A6 | A6 | A6 | A6 | 126 | 126 | 126 | 126 |
| `D8` | B7 | B7 | B7 | B7 | B7 | 124 | 124 | 124 | 124 |
| `D9` | A7 | A7 | A7 | A7 | A7 | 123 | 123 | 123 | 123 |
| `D10` | A8 | A8 | A8 | A8 | A8 | 120 | 120 | 120 | 120 |
| `D11` | A9 | A9 | A9 | A9 | A9 | 119 | 119 | 119 | 119 |
| `D12` | A10 | A10 | A10 | A10 | A10 | 117 | 117 | 117 | 117 |
| `D13` | A11 | A11 | A11 | A11 | A11 | 116 | 116 | 116 | 116 |
| `D14` | A12 | A12 | A12 | A12 | A12 | 114 | 114 | 114 | 114 |
| `D15` | A13 | A13 | A13 | A13 | A13 | 113 | 113 | 113 | 113 |
| `D16` | B11 | B11 | B11 | B11 | B11 | 111 | 111 | 111 | 111 |
| `D17` | A14 | A14 | A14 | A14 | A14 | 110 | 110 | 110 | 110 |
| `D18` | B12 | B12 | B12 | B12 | B12 | 107 | 107 | 107 | 107 |
| `D19` | A15 | A15 | A15 | A15 | A15 | 106 | 106 | 106 | 106 |
| `D20` | A16 | A16 | A16 | A16 | A16 | 104 | 104 | 104 | 104 |
| `D21` | A17 | A17 | A17 | A17 | A17 | 103 | 103 | 103 | 103 |
| `D22` | B16 | B16 | B16 | B16 | B16 | 101 | 101 | 101 | 101 |
| `D23` | C15 | C15 | C15 | C15 | C15 | 99 | 99 | 99 | 99 |
| `D24` | A18 | A18 | A18 | A18 | A18 | 97 | 97 | 97 | 97 |
| `D25` | C16 | C16 | C16 | C16 | C16 | 96 | 96 | 96 | 96 |
| `D26` | B18 | B18 | B18 | B18 | B18 | 93 | 93 | 93 | 93 |
| `D27` | D16 | D16 | D16 | D16 | D16 | 92 | 92 | 92 | 92 |
| `D28` | C18 | C18 | C18 | C18 | C18 | 90 | 90 | 90 | 90 |
| `D29` | E16 | E16 | E16 | E16 | E16 | 89 | 89 | 89 | 89 |
| `D30` | E17 | E17 | E17 | E17 | E17 | 87 | 87 | 87 | 87 |
| `D31` | D18 | D18 | D18 | D18 | D18 | 86 | 86 | 86 | 86 |
| `TT0` | P3 | P3 | P3 | P3 | P3 | 177 | 177 | 177 | 177 |
| `TT1` | P2 | P2 | P2 | P2 | P2 | 176 | 176 | 176 | 176 |
| `TM0` | N18 | N18 | N18 | N18 | N18 | 64 | 64 | 64 | 64 |
| `TM1` | M18 | M18 | M18 | M18 | M18 | 66 | 66 | 66 | 66 |
| `TM2` | K17 | K17 | K17 | K17 | K17 | 67 | 67 | 67 | 67 |
| `TLN0` | Q18 | Q18 | Q18 | Q18 | Q18 | 61 | 61 | 61 | 61 |
| `TLN1` | P18 | P18 | P18 | P18 | P18 | 63 | 63 | 63 | 63 |
| `UPA0` | Q3 | Q3 | Q3 | Q3 | Q3 | 180 | 180 | 180 | 180 |
| `UPA1` | Q1 | Q1 | Q1 | Q1 | Q1 | 179 | 179 | 179 | 179 |
| `R/W` ‡ | N16 | N16 | N16 | N16 | N16 | 58 | 58 | 58 | 58 |
| `SIZ0` | P17 | P17 | P17 | P17 | P17 | 60 | 60 | 60 | 60 |
| `SIZ1` | P16 | P16 | P16 | P16 | P16 | 54 | 54 | 54 | 54 |
| `LOCK` † | S18 | S18 | S18 | S18 | S18 | 53 | 53 | 53 | 53 |
| `LOCKE` † | R18 | R18 | R18 | R18 | R18 | 57 | 57 | 57 | 57 |
| `CIOUT` † | R1 | R1 | R1 | R1 | R1 | 182 | 182 | 182 | 182 |
| `TS` † | R16 | R16 | R16 | R16 | R16 | 48 | 48 | 48 | 48 |
| `TIP` † | R15 | R15 | R15 | R15 | R15 | 45 | 45 | 45 | 45 |
| `TA` † | T14 | T14 | T14 | T14 | T14 | 38 | 38 | 38 | 38 |
| `TEA` † | S13 | S13 | S13 | S13 | S13 | 37 | 37 | 37 | 37 |
| `TCI` † | T10 | T10 | T10 | T10 | T10 | 29 | 29 | 29 | 29 |
| `TBI` † | S11 | S11 | S11 | S11 | S11 | 31 | 31 | 31 | 31 |
| `DLE` | T9 | — | — | — | — | — | — | — | — |
| `JS0` | — | T9 | T9 | — | — | 26 | 26 | — | — |
| `SC0` | T12 | T12 | T12 | T12 | T12 | 34 | 34 | 34 | 34 |
| `SC1` | S12 | S12 | S12 | S12 | S12 | 35 | 35 | 35 | 35 |
| `MI` † | Q16 | Q16 | Q16 | Q16 | Q16 | 51 | 51 | 51 | 51 |
| `BR` † | T18 | T18 | T18 | T18 | T18 | 50 | 50 | 50 | 50 |
| `BG` † | T13 | T13 | T13 | T13 | T13 | 36 | 36 | 36 | 36 |
| `BB` † | T17 | T17 | T17 | T17 | T17 | 47 | 47 | 47 | 47 |
| `CDIS` † | T5 | T5 | T5 | T5 | T5 | 11 | 11 | 11 | 11 |
| `MDIS` † | S6 | S6 | — | S6 | — | 10 | — | 10 | — |
| `JS1` | — | — | S6 | — | S6 | — | 10 | — | 10 |
| `RSTI` † | S7 | S7 | S7 | S7 | S7 | 12 | 12 | 12 | 12 |
| `RSTO` † | R3 | R3 | R3 | R3 | R3 | 1 | 1 | 1 | 1 |
| `IPL0` † | T8 | T8 | T8 | T8 | T8 | 15 | 15 | 15 | 15 |
| `IPL1` † | T7 | T7 | T7 | T7 | T7 | 14 | 14 | 14 | 14 |
| `IPL2` † | T6 | T6 | T6 | T6 | T6 | 13 | 13 | 13 | 13 |
| `IPEND` † | S1 | S1 | S1 | S1 | S1 | 183 | 183 | 183 | 183 |
| `AVEC` † | T11 | T11 | T11 | T11 | T11 | 30 | 30 | 30 | 30 |
| `PST0` | T15 | T15 | T15 | T15 | T15 | 39 | 39 | 39 | 39 |
| `PST1` | S14 | S14 | S14 | S14 | S14 | 41 | 41 | 41 | 41 |
| `PST2` | R14 | R14 | R14 | R14 | R14 | 42 | 42 | 42 | 42 |
| `PST3` | T16 | T16 | T16 | T16 | T16 | 44 | 44 | 44 | 44 |
| `BCLK` | R7 | R7 | R7 | R7 | R7 | 18 | 18 | 18 | 18 |
| `PCLK` | R9 | R9 | R9 | — | — | 23 | 23 | — | — |
| `JS2` | — | — | — | R9 | R9 | — | — | 23 | 23 |
| `SCD` † | — | — | — | M4 | M4 | — | — | 25 | 25 |
| `LOC` | — | — | — | K4 | K4 | — | — | 6 | 6 |
| `LFO` † | — | — | — | D4 | D4 | — | — | 20 | 20 |
| `TCK` | S4 | S4 | S4 | S4 | S4 | 4 | 4 | 4 | 4 |
| `TMS` | S5 | S5 | S5 | S5 | S5 | 7 | 7 | 7 | 7 |
| `TDI` | S3 | S3 | S3 | S3 | S3 | 3 | 3 | 3 | 3 |
| `TDO` | T2 | T2 | T2 | T2 | T2 | 2 | 2 | 2 | 2 |
| `TRST` † | T3 | T3 | T3 | — | — | 6 | 6 | — | — |
| `VCC` | 27 pins | 27 pins | 27 pins | 27 pins | 27 pins | 27 pins | 27 pins | 30 pins | 30 pins |
| `GND` | 40 pins | 40 pins | 40 pins | 40 pins | 40 pins | 45 pins | 45 pins | 40 pins | 40 pins |
| `NC` | — | — | — | T3, T9 | T3, T9 | — | — | 26 | 26 |

## Power and ground

**`pga_mc68040`** (MC68040, 179-pin PGA (RC))

- `VCC`: S8, S16, R2, R5, R8, R12, R17, M2, M3, M17, L16, J3, J16, H3, H16, G2, G17, C2, C5, C8, C10, C12, C14, C17, B5, B9, B14
- `GND`: T4, S2, S9, S10, S15, S17, R4, R6, R10, R11, R13, Q2, Q17, N2, N17, M16, L2, L3, L17, K3, K16, H2, H17, F2, F17, D2, D17, C6, C7, C9, C11, C13, B2, B4, B6, B8, B10, B13, B15, B17

**`pga_mc68lc040`** (MC68LC040, 179-pin PGA (RC))

- `VCC`: S8, S16, R2, R5, R8, R12, R17, M2, M3, M17, L16, J3, J16, H3, H16, G2, G17, C2, C5, C8, C10, C12, C14, C17, B5, B9, B14
- `GND`: T4, S2, S9, S10, S15, S17, R4, R6, R10, R11, R13, Q2, Q17, N2, N17, M16, L2, L3, L17, K3, K16, H2, H17, F2, F17, D2, D17, C6, C7, C9, C11, C13, B2, B4, B6, B8, B10, B13, B15, B17

**`pga_mc68ec040`** (MC68EC040, 179-pin PGA (RC))

- `VCC`: S8, S16, R2, R5, R8, R12, R17, M2, M3, M17, L16, J3, J16, H3, H16, G2, G17, C2, C5, C8, C10, C12, C14, C17, B5, B9, B14
- `GND`: T4, S2, S9, S10, S15, S17, R4, R6, R10, R11, R13, Q2, Q17, N2, N17, M16, L2, L3, L17, K3, K16, H2, H17, F2, F17, D2, D17, C6, C7, C9, C11, C13, B2, B4, B6, B8, B10, B13, B15, B17

**`pga_mc68040v`** (MC68040V, 182-pin PGA (RC))

- `VCC`: S8, S16, R2, R5, R8, R12, R17, M2, M3, M17, L16, J3, J16, H3, H16, G2, G17, C2, C5, C8, C10, C12, C14, C17, B5, B9, B14
- `GND`: T4, S2, S9, S10, S15, S17, R4, R6, R10, R11, R13, Q2, Q17, N2, N17, M16, L2, L3, L17, K3, K16, H2, H17, F2, F17, D2, D17, C6, C7, C9, C11, C13, B2, B4, B6, B8, B10, B13, B15, B17

**`pga_mc68ec040v`** (MC68EC040V, 182-pin PGA (RC))

- `VCC`: S8, S16, R2, R5, R8, R12, R17, M2, M3, M17, L16, J3, J16, H3, H16, G2, G17, C2, C5, C8, C10, C12, C14, C17, B5, B9, B14
- `GND`: T4, S2, S9, S10, S15, S17, R4, R6, R10, R11, R13, Q2, Q17, N2, N17, M16, L2, L3, L17, K3, K16, H2, H17, F2, F17, D2, D17, C6, C7, C9, C11, C13, B2, B4, B6, B8, B10, B13, B15, B17

**`qfp_mc68lc040`** (MC68LC040, 184-pin QFP (FE))

- `VCC`: 9, 19, 21, 32, 43, 49, 56, 62, 69, 75, 81, 88, 94, 100, 102, 109, 115, 122, 128, 136, 143, 149, 155, 161, 168, 175, 181
- `GND`: 5, 8, 16, 17, 20, 22, 24, 25, 27, 28, 33, 40, 46, 52, 55, 59, 65, 68, 72, 78, 84, 85, 91, 95, 98, 105, 108, 112, 118, 121, 125, 130, 132, 135, 139, 140, 146, 152, 158, 162, 165, 171, 174, 178, 184

**`qfp_mc68ec040`** (MC68EC040, 184-pin QFP (FE))

- `VCC`: 9, 19, 21, 32, 43, 49, 56, 62, 69, 75, 81, 88, 94, 100, 102, 109, 115, 122, 128, 136, 143, 149, 155, 161, 168, 175, 181
- `GND`: 5, 8, 16, 17, 20, 22, 24, 25, 27, 28, 33, 40, 46, 52, 55, 59, 65, 68, 72, 78, 84, 85, 91, 95, 98, 105, 108, 112, 118, 121, 125, 130, 132, 135, 139, 140, 146, 152, 158, 162, 165, 171, 174, 178, 184

**`qfp_mc68040v`** (MC68040V, 184-pin QFP (FE))

- `VCC`: 9, 16, 19, 21, 32, 43, 49, 56, 62, 69, 75, 81, 84, 88, 94, 100, 102, 109, 115, 122, 128, 136, 140, 143, 149, 155, 161, 168, 175, 181
- `GND`: 5, 8, 17, 22, 24, 27, 28, 33, 40, 46, 52, 55, 59, 65, 68, 72, 78, 85, 91, 95, 98, 105, 108, 112, 118, 121, 125, 130, 132, 135, 139, 146, 152, 158, 162, 165, 171, 174, 178, 184

**`qfp_mc68ec040v`** (MC68EC040V, 184-pin QFP (FE))

- `VCC`: 9, 16, 19, 21, 32, 43, 49, 56, 62, 69, 75, 81, 84, 88, 94, 100, 102, 109, 115, 122, 128, 136, 140, 143, 149, 155, 161, 168, 175, 181
- `GND`: 5, 8, 17, 22, 24, 27, 28, 33, 40, 46, 52, 55, 59, 65, 68, 72, 78, 85, 91, 95, 98, 105, 108, 112, 118, 121, 125, 130, 132, 135, 139, 146, 152, 158, 162, 165, 171, 174, 178, 184


## How the drawings were read

The drawings have a real text layer, so nothing here was read by eye. A grid array's
label is assigned to the row letter level with its pin circle and the column number
under its centre (bottom view, rows T at the top to A, columns 1 to 18), and no cell may
be claimed twice. A quad flat pack's labels are counted anticlockwise from pin 1, the
first on the bottom edge at the left (top view), 46 to a side; each drawing prints some
two dozen pin numbers around its body, and every one of them falls beside the pin the
count gives it. Overbars are drawn as lines, not set as text, so a label is taken as
active low when a short line runs along its top edge.

`make-pin-assignments.py` writes nothing unless all of the following hold:

- **Section 6's boundary-scan description agrees with the MC68040 grid array on every
  one of its 179 pins.** Its `PIN_MAP_STRING` places each signal and each of the 67
  power pins; it is an independent statement of the same pinout, written for test
  tools rather than drawn.
- **The power-pin table under each drawing agrees with the drawing**, except for the one
  pin described below.
- **Each part's drawing differs from the one it is described against in exactly the
  pins the manual says** — the MC68LC040 renames `DLE` to `JS0`; the MC68EC040 also
  renames `MDIS` to `JS1`; the MC68040V and MC68EC040V lose `PCLK` (to `JS2`) and
  `TRST`, and gain `LFO`, `LOC` and `SCD` — with the exceptions described below.
- **Each part's two packages carry the same signals.**
- **Every signal is overbarred in every drawing that carries it, or in none.**

## What the drawings show

- **The addendum's S6 correction, confirmed — and its page numbers corrected.** The
  power-pin tables on pages 12-2, 12-3 and 12-4 list grid-array pin S6 as Internal Logic
  ground, while the drawings above them put `MDIS` (`JS1` on the MC68EC040) there.
  Section 6's boundary-scan map settles it: `MDIS` is S6, and S6 is not among its 12
  internal-logic grounds. The 1998 addendum reports this for pages 12-2, 12-3 and
  **12-5**; 12-5 is correct, and the third faulty page is **12-4**. Appendix B says the
  MC68EC040's `JS1` "cannot float" and must be tied to GND or V<sub>CC</sub> — an input,
  then, not a ground pin.
- **The same mistake in the quad flat pack tables, which the addendum does not
  mention.** Pages 12-6 and 12-7 list pin 10 under Internal Logic ground; the drawings
  put `MDIS` (`JS1` on the MC68EC040) on pin 10.
- **The MC68040V and MC68EC040V quad flat pack moves three ground pins to
  V<sub>CC</sub>** — 16, 84 and 140, which the other two quad flat packs draw as `GND`
  and their tables list among the output-driver grounds. The grid array of the same
  parts makes no such change, and page 12-8 prints no power-pin table to confirm it.
  These columns show the pins as drawn.
- **Both drawings of the MC68040V and MC68EC040V leave the `JS0` position unconnected**
  — grid-array pin T9, quad-flat-pack pin 26 — although Section 1 says the MC68040V
  renames `DLE` to `JS0`, and Figure C-1, the signal groups of the two parts, lists
  `JS0`. The drawings print `NC`.
- **They lose `TRST` differently in their two packages.** Appendix C says neither part
  has a `TRST` pin. The grid array prints its position T3 as `N/C` and puts the three
  new signals on pins of their own (D4, K4, M4) inside the ring; the quad flat pack,
  which cannot grow, puts `LOC` on `TRST`'s pin 6 and `LFO` and `SCD` on two former
  grounds, 20 and 25.
- **The MC68040V/MC68EC040V grid array prints `N/C` on one unconnected pin (T3) and `NC`
  on the other (T9).** Both are `NC` here.
- **The three quad flat packs print the test data output `TD0`, with a zero**, on pin 2.
  The grid arrays, Table 5-1 and the boundary-scan description all spell it `TDO`, as
  it is here.
- **The MC68EC040V has no drawing of its own.** The MC68040V drawings mark `MDIS` with
  an asterisk and say "On MC68EC040V this pin is called JS1"; the `*_mc68ec040v` columns
  are those drawings with that one pin renamed. The double asterisks on `JS2` and on two
  grounds (grid array B4 and S10, quad flat pack 28 and 132) mark pins "in the JTAG scan
  chain. On an MC68040 design JS2 = GND; on an MC68060 design JS2 = CLK."
- **There is no MC68040 quad flat pack**, matching §12.1, which offers the FE package
  only as the MC68LC040, MC68EC040 and MC68040V.
