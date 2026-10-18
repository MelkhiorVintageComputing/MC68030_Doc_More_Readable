# Figure 11-1. Clock Input Timing Diagram

M68040 User's Manual. The source draws this figure as Figure 11-1 (PDF page 331, MC68040), Figure A-4 (PDF page 369, MC68LC040), Figure B-7 (PDF page 389, MC68EC040), Figure C-12 (PDF page 417, MC68040V/MC68EC040V).

![Figure 11-1](figure-11-01-clock-input-timing.svg)

The horizontal axis is time, measured from BCLK: BCLK rises at each grid line it crosses going up. The source places everything schematically - nothing is to scale - so read the ordering and what each callout measures from the drawing, and the numbers from the tables below.

Drawn by hand: it has two clocks, at different rates, and its callouts are measured against voltage thresholds rather than clock edges. The dashed BCLK edges bound the PCLK-to-BCLK skew, specification 10, in either direction. The MC68040V and MC68EC040V have no PCLK: Figure C-12 draws BCLK alone, and their table has no specifications 1 to 4 or 10.

## Specifications marked on this figure

Each cell is *minimum / maximum*, as printed; an em dash is the manual's own "not specified". A part missing from a section below has no such table. Every limit comes from [`ac-electrical-specifications.csv`](ac-electrical-specifications.csv).

### MC68040

Clock AC timing:

| Spec | Characteristic | 25 MHz | 33 MHz | 40 MHz | Unit |
|---|---|--:|--:|--:|---|
| 1 | PCLK Cycle Time | 20 / 25 | 15 / 25 | 12.5 / 25 | ns |
| 2 | PCLK Rise Time | — / 1.7 | — / 1.7 | — / 1.5 | ns |
| 3 | PCLK Fall Time | — / 1.6 | — / 1.6 | — / 1.5 | ns |
| 4a<sup>&ast;</sup> | PCLK Pulse Width High Measured at 1.5 V | 9.50 / 10.50 | 7 / 8 | 5.75 / 6.75 | ns |
| 4b<sup>&ast;</sup> | PCLK Pulse Width Low Measured at 1.5 V | 9.50 / 10.50 | 7 / 8 | 5.75 / 6.75 | ns |
| 5 | BCLK Cycle Time | 40 / 60 | 30 / 60 | 25 / 50 | ns |
| 6,7 | BCLK Rise and Fall Time | — / 4 | — / 3 | — / 3 | ns |
| 8a<sup>&ast;</sup> | BCLK Pulse Width High Measured at 1.5 V | 16 / 24 | 12 / 18 | 10 / 15 | ns |
| 8b<sup>&ast;</sup> | BCLK Pulse Width Low Measured at 1.5 V | 16 / 24 | 12 / 18 | 10 / 15 | ns |
| 10 | PCLK to BCLK Skew | — / 9 | — / n/a | — / n/a | ns |

Notes printed under those tables:

- **&ast;** Specification value at maximum frequency of operation. *(clock table)*

### MC68LC040

Clock AC timing:

| Spec | Characteristic | 20 MHz | 25 MHz | 33 MHz | 40 MHz | Unit |
|---|---|--:|--:|--:|--:|---|
| 1 | PCLK Cycle Time | 25 / 30 | 20 / 30 | 15 / 30 | 12.5 / 25 | nS |
| 2 | PCLK Rise Time | — / 1.7 | — / 1.7 | — / 1.7 | — / 1.5 | nS |
| 3 | PCLK Fall Time | — / 1.6 | — / 1.6 | — / 1.6 | — / 1.5 | nS |
| 4a<sup>&ast;</sup> | PCLK Pulse Width High Measured at 1.5 V | 12 / 13 | 9.5 / 10.5 | 7 / 8 | 5.75 / 6.75 | nS |
| 4b<sup>&ast;</sup> | PCLK Pulse Width Low Measured at 1.5 V | 12 / 13 | 9.5 / 10.5 | 7 / 8 | 5.75 / 6.75 | nS |
| 5 | BCLK Cycle Time | 50 / 60 | 40 / 60 | 30 / 60 | 25 / 50 | nS |
| 6,7 | BCLK Rise and Fall Time | — / 4 | — / 4 | — / 3 | — / 3 | nS |
| 8a<sup>&ast;</sup> | BCLK Pulse Width High Measured at 1.5 V | 20 / 30 | 16 / 24 | 12 / 18 | 10 / 15 | nS |
| 8b<sup>&ast;</sup> | BCLK Pulse Width Low Measured at 1.5 V | 20 / 30 | 16 / 24 | 12 / 18 | 10 / 15 | nS |
| 10 | PCLK to BCLK Skew | — / 9 | — / 9 | — / N/A | — / N/A | nS |

Notes printed under those tables:

- **&ast;** Specification value at maximum frequency of operation. *(clock table)*

### MC68EC040

Clock AC timing:

| Spec | Characteristic | 20 MHz | 25 MHz | 33 MHz | 40 MHz | Unit |
|---|---|--:|--:|--:|--:|---|
| 1 | PCLK Cycle Time | 25 / 30 | 20 / 30 | 15 / 30 | 12.5 / 25 | nS |
| 2 | PCLK Rise Time | — / 1.7 | — / 1.7 | — / 1.7 | — / 1.5 | nS |
| 3 | PCLK Fall Time | — / 1.6 | — / 1.6 | — / 1.6 | — / 1.5 | nS |
| 4a<sup>&ast;</sup> | PCLK Pulse Width High Measured at 1.5 V | 12 / 13 | 9.5 / 10.5 | 7 / 8 | 5.75 / 6.75 | nS |
| 4b<sup>&ast;</sup> | PCLK Pulse Width Low Measured at 1.5 V | 12 / 13 | 9.5 / 10.5 | 7 / 8 | 5.75 / 6.75 | nS |
| 5 | BCLK Cycle Time | 50 / 60 | 40 / 60 | 30 / 60 | 25 / 50 | nS |
| 6,7 | BCLK Rise and Fall Time | — / 4 | — / 4 | — / 3 | — / 3 | nS |
| 8a<sup>&ast;</sup> | BCLK Pulse Width High Measured at 1.5 V | 20 / 30 | 16 / 24 | 12 / 18 | 10 / 15 | nS |
| 8b<sup>&ast;</sup> | BCLK Pulse Width Low Measured at 1.5 V | 20 / 30 | 16 / 24 | 12 / 18 | 10 / 15 | nS |
| 10 | PCLK to BCLK Skew | — / 9 | — / 9 | — / N/A | — / N/A | nS |

Notes printed under those tables:

- **&ast;** Specification value at maximum frequency of operation. *(clock table)*

### MC68040V/MC68EC040V

Clock AC timing:

| Spec | Characteristic | 0–16.67 MHz | 25 MHz | 33 MHz | Unit |
|---|---|--:|--:|--:|---|
| 5 | BCLK Cycle Time | 60 / — | 40 / 60 | 30 / 60 | ns |
| 6,7<sup>1</sup> | BCLK Rise and Fall Time | — / 2 | — / 2 | — / 2 | ns |
| 8a<sup>2</sup> | BCLK Pulse Width High Measured at 1.5 V | 28.5 / — | 18 / 22 | 13.63 / 16.66 | ns |
| 8b<sup>2</sup> | BCLK Pulse Width Low Measured at 1.5 V | 28.5 / — | 18 / 22 | 13.63 / 16.66 | ns |

Notes printed under those tables:

- **1** Rising and falling edges of BCLK must be monotonic. *(clock table)*
- **2** Specification value at maximum frequency of operation. BCLK must not exceed 16.67 MHz for low frequency operation *(clock table)*

The figure is drawn by hand; this page by `make-figure-pages.py`.
