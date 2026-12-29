# M68060 family — pin assignments by package

The MC68060, MC68LC060 and MC68EC060 are pin compatible (Appendices A and B), and were
drawn in four packages by three documents. This puts the four drawings side by side: one
row per signal, one column per package, and in each cell the pin that carries the signal.

**Two of the four packages are not in the manual, and one of the manual's two is
withdrawn** — the addendum to the manual and the errata sheet are applied here, as the
`status` of each package says:

- the **208-pin CQFP** of §13.2.2 is no longer offered, for any of the three parts
  ([addendum MC68060UMAD/AD](README.md#erratum-ad1), 25 March 1998; the page itself
  carries a diagonal "QFP PACKAGE NOT AVAILABLE — UPDATED 3/25/98"). It is kept here,
  as printed, for boards built before then;
- the errata sheet's item [G4](README.md#erratum-g4) replaces it with a **240-pin CQFP**,
  for the MC68LC060 and MC68EC060 only — "the full 68060 with FPU will only be offered
  in the PGA package". Its pinout is the one-page drawing `MC68060PP2.pdf`;
- the **304-ball TBGA**, also MC68LC060 and MC68EC060 only, is drawn by
  `MC68060ZUPOD.pdf` ("TBGA 304 BALL DEFINITION", Rev D, 12/7/98, marked "Motorola
  Confidential"), and its case outline, Case 1137B-01, by `MC68060CO.pdf`; the manual
  mentions it only for its θ<sub>JC</sub> in §12.2.

**An empty cell (—) means the package has no such pin.** `EVDD`/`EVSS` (output-driver
power and ground) and `IVDD`/`IVSS` (internal logic) occupy dozens of pins each; the main
table counts them, and [Power, ground and unconnected pins](#power-ground-and-unconnected-pins)
lists them. `NC` is a location the package has and leaves unconnected; the grid array's
are listed by the boundary-scan description, since the drawing leaves them blank.

Signals marked † are active low: the drawings set an overbar over them. `R/W` ‡ has its
overbar over the W alone. The CSV's `active_low` column says the same: `yes`, `no` or
`W only`. `MDIS` is called `JS0` on the MC68EC060, "for boundary scan purposes only"
(Appendix B).

The same data is in [`pin-assignments.csv`](pin-assignments.csv), with the package
columns described in [`pin-assignment-packages.csv`](pin-assignment-packages.csv). All
three are written by [`make-pin-assignments.py`](make-pin-assignments.py).

## The packages

| Column | Parts | Package | Source | Page (printed / PDF) | Pins | Status |
|---|---|---|---|---|--:|---|
| `pga` | MC68060, MC68LC060, MC68EC060 | 223-location PGA (RC suffix), 206 pins | MC68060UM §13.2.1 | 13-2 / 356 | 206 | offered (§13.1) |
| `cqfp208` | MC68060, MC68LC060, MC68EC060 | 208-pin CQFP (FE suffix) | MC68060UM §13.2.2 | 13-3 / 357 | 208 | withdrawn: addendum MC68060UMAD/AD (25 March 1998); errata G4 |
| `cqfp240` | MC68LC060, MC68EC060 | 240-pin CQFP | MC68060PP2 | — | 240 | replaces the 208-pin CQFP for the MC68LC060 and MC68EC060 (errata G4) |
| `tbga304` | MC68LC060, MC68EC060 | 304-ball TBGA (Case 1137B-01) | MC68060ZUPOD Rev D (12/7/98); case outline MC68060CO | — | 304 | not in the manual but for its θJC (§12.2); sheet marked "Motorola Confidential" |

## Pins by signal

| Signal | `pga` | `cqfp208` | `cqfp240` | `tbga304` |
|---|:-:|:-:|:-:|:-:|
| `A0` | L18 | 80 | 92 | L22 |
| `A1` | K18 | 81 | 93 | L21 |
| `A2` | J17 | 85 | 98 | K21 |
| `A3` | J18 | 86 | 99 | K20 |
| `A4` | H18 | 88 | 101 | J22 |
| `A5` | G18 | 91 | 104 | J21 |
| `A6` | G16 | 93 | 106 | H21 |
| `A7` | F18 | 94 | 107 | H22 |
| `A8` | E18 | 96 | 109 | G22 |
| `A9` | F16 | 98 | 111 | G21 |
| `A10` | P1 | 193 | 221 | R3 |
| `A11` | N3 | 191 | 219 | R2 |
| `A12` | N1 | 190 | 218 | P3 |
| `A13` | M1 | 188 | 216 | P2 |
| `A14` | L1 | 186 | 214 | N3 |
| `A15` | K1 | 185 | 213 | N2 |
| `A16` | K2 | 182 | 210 | M3 |
| `A17` | J1 | 181 | 209 | L2 |
| `A18` | H1 | 179 | 207 | L3 |
| `A19` | J2 | 177 | 205 | K2 |
| `A20` | G1 | 176 | 204 | K3 |
| `A21` | F1 | 174 | 202 | J2 |
| `A22` | E1 | 172 | 200 | J3 |
| `A23` | G3 | 171 | 199 | H2 |
| `A24` | D1 | 168 | 196 | H3 |
| `A25` | F3 | 167 | 195 | H4 |
| `A26` | E2 | 165 | 193 | G2 |
| `A27` | C1 | 163 | 191 | G3 |
| `A28` | E3 | 162 | 190 | F2 |
| `A29` | B1 | 160 | 188 | F3 |
| `A30` | D3 | 158 | 186 | E2 |
| `A31` | A1 | 157 | 185 | E3 |
| `CLA` † | K15 | 83 | 95 | K22 |
| `D0` | C3 | 154 | 174 | C6 |
| `D1` | B3 | 153 | 173 | B6 |
| `D2` | C4 | 151 | 171 | C7 |
| `D3` | A2 | 149 | 169 | B7 |
| `D4` | A3 | 148 | 168 | B8 |
| `D5` | A4 | 146 | 166 | C8 |
| `D6` | A5 | 144 | 164 | B9 |
| `D7` | A6 | 143 | 163 | C9 |
| `D8` | B7 | 140 | 160 | B10 |
| `D9` | A7 | 139 | 159 | C10 |
| `D10` | A8 | 137 | 157 | B11 |
| `D11` | A9 | 135 | 155 | D11 |
| `D12` | A10 | 134 | 154 | C11 |
| `D13` | A11 | 132 | 152 | C12 |
| `D14` | A12 | 130 | 150 | B12 |
| `D15` | A13 | 129 | 149 | C13 |
| `D16` | B11 | 126 | 146 | B13 |
| `D17` | A14 | 125 | 145 | C14 |
| `D18` | B12 | 123 | 143 | B14 |
| `D19` | A15 | 121 | 141 | C15 |
| `D20` | A16 | 120 | 140 | B15 |
| `D21` | A17 | 118 | 138 | C16 |
| `D22` | B16 | 116 | 136 | B16 |
| `D23` | C15 | 115 | 135 | C17 |
| `D24` | A18 | 112 | 132 | B17 |
| `D25` | C16 | 110 | 130 | B18 |
| `D26` | B18 | 108 | 128 | C18 |
| `D27` | D16 | 107 | 127 | C19 |
| `D28` | C18 | 104 | 117 | E21 |
| `D29` | E16 | 103 | 116 | E22 |
| `D30` | E17 | 101 | 114 | F21 |
| `D31` | D18 | 99 | 112 | F22 |
| `TT0` | P3 | 196 | 224 | T2 |
| `TT1` | P2 | 195 | 223 | R4 |
| `TM0` | N18 | 74 | 86 | N21 |
| `TM1` | M18 | 76 | 88 | N22 |
| `TM2` | K17 | 77 | 89 | M21 |
| `TLN0` | Q18 | 65 | 77 | T21 |
| `TLN1` | P18 | 72 | 84 | P22 |
| `UPA0` | Q3 | 201 | 229 | U3 |
| `UPA1` | Q1 | 200 | 228 | U2 |
| `R/W` ‡ | N16 | 71 | 83 | P20 |
| `SIZ0` | P17 | 66 | 78 | R22 |
| `SIZ1` | P16 | 68 | 80 | R21 |
| `LOCK` † | S18 | 61 | 73 | U22 |
| `LOCKE` † | R18 | 62 | 74 | T22 |
| `CIOUT` † | R1 | 203 | 231 | V2 |
| `BS0` † | Q4 | 9 | 13 | AA7 |
| `BS1` † | Q5 | 11 | 15 | AB7 |
| `BS2` † | Q6 | 13 | 17 | AA8 |
| `BS3` † | Q7 | 14 | 18 | AB8 |
| `TS` † | R16 | 51 | 55 | AB19 |
| `TIP` † | R15 | 52 | 56 | AA19 |
| `SAS` † | Q14 | 47 | 51 | AB18 |
| `TA` † | T14 | 37 | 41 | Y15 |
| `TRA` † | Q12 | 35 | 39 | AB14 |
| `TEA` † | S13 | 36 | 40 | AB15 |
| `TBI` † | S11 | 30 | 34 | AA13 |
| `TCI` † | T10 | 28 | 32 | Y13 |
| `SNOOP` † | P15 | 55 | 67 | W21 |
| `BR` † | T18 | 59 | 71 | U21 |
| `BG` † | T13 | 34 | 38 | AA14 |
| `BGR` † | Q11 | 33 | 37 | AB13 |
| `BTT` † | Q15 | 48 | 52 | AA18 |
| `BB` † | T17 | 56 | 68 | V21 |
| `CDIS` † | T5 | 16 | 20 | AA9 |
| `MDIS` † | S6 | 15 | 19 | AB9 |
| `RSTI` † | S7 | 19 | 23 | AA10 |
| `RSTO` † | R3 | 3 | 7 | AA5 |
| `IPL0` † | T8 | 22 | 26 | AB11 |
| `IPL1` † | T7 | 21 | 25 | AB10 |
| `IPL2` † | T6 | 20 | 24 | Y10 |
| `IPEND` † | S1 | 205 | 233 | V3 |
| `AVEC` † | T11 | 29 | 33 | AB12 |
| `PST0` | T15 | 38 | 42 | AA15 |
| `PST1` | S14 | 39 | 43 | AB16 |
| `PST2` | R14 | 41 | 45 | AA16 |
| `PST3` | T16 | 43 | 47 | AB17 |
| `PST4` | Q13 | 44 | 48 | AA17 |
| `CLK` | R9 | 25 | 29 | Y12 |
| `CLKEN` † | Q8 | 23 | 27 | Y11 |
| `JTAG` † | T4 | 8 | 12 | AB6 |
| `TCK` | S4 | 208 | 236 | W3 |
| `TMS` | S5 | 7 | 11 | AA6 |
| `TDI` | S3 | 206 | 234 | V4 |
| `TDO` | T2 | 5 | 9 | AB5 |
| `TRST` † | T3 | 207 | 235 | W2 |
| `THERM1` | M15 | 57 | 69 | V22 |
| `THERM0` | L15 | 70 | 82 | P21 |
| `EVDD` | 25 pins | 25 pins | 25 pins | 25 pins |
| `EVSS` | 25 pins | 25 pins | 26 pins | 69 pins |
| `IVDD` | 16 pins | 16 pins | 16 pins | 16 pins |
| `IVSS` | 18 pins | 20 pins | 20 pins | 72 pins |
| `NC` | 17 pins | — | 31 pins | — |

## Power, ground and unconnected pins

**`pga`** (MC68060, MC68LC060, MC68EC060, 223-location PGA (RC suffix), 206 pins)

- `EVDD`: S16, R2, R17, Q10, P4, N15, M2, M17, L4, J4, J15, G2, G4, G15, G17, E4, D8, D10, D12, D15, C2, C17, B5, B9, B14
- `EVSS`: S2, S15, S17, Q2, Q9, Q17, N2, N17, L2, L17, H2, H17, F2, F4, F17, D2, D17, B2, B4, B6, B8, B10, B13, B15, B17
- `IVDD`: S8, R5, R8, R12, M3, L16, J3, J16, H3, H16, E15, C5, C8, C10, C12, C14
- `IVSS`: S9, S10, R4, R6, R11, R13, M16, L3, K3, K16, H4, H15, F15, C6, C7, C9, C11, C13
- `NC`: T9, T12, S12, R7, R10, Q16, N4, M4, K4, D4, D5, D6, D7, D9, D11, D13, D14

**`cqfp208`** (MC68060, MC68LC060, MC68EC060, 208-pin CQFP (FE suffix))

- `EVDD`: 6, 12, 40, 50, 60, 69, 75, 82, 92, 97, 102, 111, 119, 124, 133, 138, 147, 152, 159, 164, 173, 178, 187, 192, 202
- `EVSS`: 4, 10, 42, 49, 58, 67, 73, 84, 87, 95, 100, 109, 117, 122, 131, 136, 145, 150, 161, 166, 175, 180, 189, 194, 204
- `IVDD`: 1, 18, 32, 45, 54, 63, 78, 89, 105, 114, 127, 141, 156, 170, 184, 198
- `IVSS`: 2, 17, 24, 26, 27, 31, 46, 53, 64, 79, 90, 106, 113, 128, 142, 155, 169, 183, 197, 199

**`cqfp240`** (MC68LC060, MC68EC060, 240-pin CQFP)

- `EVDD`: 10, 16, 44, 54, 72, 81, 87, 94, 105, 110, 115, 131, 139, 144, 153, 158, 167, 172, 187, 192, 201, 206, 215, 220, 230
- `EVSS`: 8, 14, 46, 53, 70, 79, 85, 96, 97, 100, 108, 113, 129, 137, 142, 151, 156, 165, 170, 189, 194, 203, 208, 217, 222, 232
- `IVDD`: 5, 22, 36, 49, 66, 75, 90, 102, 125, 134, 147, 161, 176, 198, 212, 226
- `IVSS`: 6, 21, 28, 30, 31, 35, 50, 65, 76, 91, 103, 126, 133, 148, 162, 175, 197, 211, 225, 227
- `NC`: 1, 2, 3, 4, 57, 58, 59, 60, 61, 62, 63, 64, 118, 119, 120, 121, 122, 123, 124, 177, 178, 179, 180, 181, 182, 183, 184, 237, 238, 239, 240

**`tbga304`** (MC68LC060, MC68EC060, 304-ball TBGA (Case 1137B-01))

- `EVDD`: D7, D8, D10, D12, D14, D15, D17, F4, F20, G4, G20, H20, K4, L4, L20, N4, N20, P4, R20, U4, U20, Y7, Y8, Y16, Y18
- `EVSS`: A1, A2, A3, B1, B2, B3, C1, C2, C3, D1, D2, D3, D4, D21, D22, D23, E1, E4, E20, E23, F1, F23, G1, G23, H1, H23, J1, J23, K1, K23, L1, L23, M1, M2, M22, M23, N1, N23, P1, P23, R1, R23, T1, T23, U1, U23, V1, V23, W1, W4, W20, W22, W23, Y1, Y2, Y3, Y20, Y21, Y22, Y23, AA21, AA22, AA23, AB21, AB22, AB23, AC21, AC22, AC23
- `IVDD`: D6, D9, D13, D16, D18, J4, J20, M4, M20, T4, T20, V20, Y6, Y9, Y14, Y17
- `IVSS`: A4, A5, A6, A7, A8, A9, A10, A11, A12, A13, A14, A15, A16, A17, A18, A19, A20, A21, A22, A23, B4, B5, B19, B20, B21, B22, B23, C4, C5, C20, C21, C22, C23, D5, D19, D20, T3, Y4, Y5, Y19, AA1, AA2, AA3, AA4, AA11, AA12, AA20, AB1, AB2, AB3, AB4, AB20, AC1, AC2, AC3, AC4, AC5, AC6, AC7, AC8, AC9, AC10, AC11, AC12, AC13, AC14, AC15, AC16, AC17, AC18, AC19, AC20


## How the drawings were read

All four drawings have a real text layer, so nothing here was read by eye. A grid
array's label is assigned to the row letter level with its pin circle and the column
number under its centre (rows T at the top to A, columns 1 to 18), and every label must
have a circle above it and every circle a label. A quad flat pack's labels are counted
anticlockwise (top view) — the 208-pin from the top of its left side, 52 a side, the
240-pin from the left of its bottom side, 60 a side — and every pin number the drawing
prints around its body (12 and 25 of them) falls beside the pin the count gives it. The
ball grid array's 304 balls are circles on a 23 × 23 grid four deep around the edge;
each label goes to the ball above it, and every ball has one. The sheet prints only its
corner balls' names, so the rest are numbered on the lettering its case outline prints:
rows A to AC from the top, without I, O, Q, S, X or Z, and columns 1 to 23. Overbars are drawn as
lines, not set as text, so a label is taken as active low when a short line runs along
its top edge.

`make-pin-assignments.py` writes nothing unless all of the following hold:

- **§9.1.6's boundary-scan description agrees with the grid array on every one of its
  206 pins**, and its list of 17 no-connects is exactly the drawing's blank locations.
  Its `PIN_MAP_STRING` places each signal and each power pin; it is an independent
  statement of the same pinout, written for test tools rather than drawn.
- **The grid array's caption adds up**: 223 locations, 206 used, 122 signal pins, 50
  EVDD/EVSS, 34 IVDD/IVSS, 17 no-connects. The 208-pin CQFP's: 122, 50 and 36.
- **The power-pin tables under the manual's two drawings agree with the drawings**, pin
  for pin, but for one known fault.
- **The TBGA's case outline has the grid assumed for it**: 304 balls, rows A to AC and
  columns 1 to 23.
- **Every package carries the same 122 signals, once each.**
- **Every signal is overbarred in every drawing, or in none**, but for four known faults
  of the TBGA sheet.

## What the drawings show

- **`JTAGENB` in the boundary-scan description is three pins** — T4, which the drawing
  labels `JTAG`, and F15 and S10, which it labels `IVSS`. The description's
  `COMPLIANCE_PATTERNS` requires all three low for IEEE 1149.1 operation, which two
  ground pins always are; the table here shows F15 and S10 as `IVSS`, as drawn.
- **The 208-pin CQFP and the TBGA print `RST0` and `TD0` with zeros**, and the TBGA calls
  the clock `CLKIN`. The grid array, Table 2-1 and the boundary-scan description spell
  them `RSTO`, `TDO` and `CLK`, as they are here.
- **The 240-pin CQFP prints its unconnected pins `N/C`**; they are `NC` here.
- **The TBGA sheet's overbars are wrong on four signals.** It draws none over `LOCKE` and
  `CLKEN`, which the other three drawings overbar, and draws one over `THERM1` and part of
  one over `THERM0`, the thermal resistor's two ends, which none of the others does. The
  other three drawings are taken.
- **The power table under the 208-pin CQFP lists pin 53 twice and omits 45 and 54.**
  Its internal-logic V<sub>CC</sub> entry reads "1, 18, 32, 53, 63, …", and 53 is also
  among its internal-logic grounds. The drawing puts `IVDD` on 45 and 54 and `IVSS` on
  53: that makes the 36 IVDD/IVSS the drawing's caption counts (the table's lists make
  35, one of them twice), and pairs every `IVDD` with an `IVSS` beside it, as at the
  other fourteen pairs. The drawing is taken.
