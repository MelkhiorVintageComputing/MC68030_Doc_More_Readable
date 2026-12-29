# Figure 12-2. Clock Input Timing Diagram

MC68851 Paged Memory Management Unit User's Manual, page 12-3 (PDF page 247 of `../MC68851_PMMU_Users_Manual_3ed_1988.pdf`; in this directory, part `15-section-12-electrical-specifications.pdf`).

![Figure 12-2](figure-12-02-clock-input-timing.svg)

A single clock waveform with no bus states to lay out against, so it is drawn directly rather than with the timing-diagram engine. The thresholds and what each callout measures are the source's.

## Specifications marked on this figure

Each cell is *minimum / maximum*, as printed in §12.5 (clock input, printed page 12-3) and §12.6 (all bus operations, 12-4 to 12-8); an em dash is the manual's own "not specified". A letter in superscript is a note of the table, given in full below it; **Mode** is the table's own column (note b: T table walk, M mapping for a logical master - MS synchronous, MA asynchronous, MX either - O access to the MC68851's registers, X any). Every limit comes from [`ac-electrical-specifications.csv`](ac-electrical-specifications.csv).

| Spec | Characteristic | Mode | 12.5 MHz | 16.67 MHz | 20 MHz | Unit |
|---|---|---|--:|--:|--:|---|
| — | Frequency of Operation | — | 8.0 / 12.5 | 8.0 / 16.67 | 10 / 20 | MHz |
| 1 | Cycle Time | — | 80 / 125 | 60 / 125 | 50 / 100 | ns |
| 2, 3 | Clock Pulse Width | — | 32 / 87 | 24 / 95 | 19 / 81 | ns |
| 4, 5 | Clock Rise and Fall Time | — | — / 5 | — / 5 | — / 5 | ns |

Every callout on the figure is cited for it in the tables' "Figure Ref." column, and every specification cited for it is drawn.

The figure is drawn by [`make-figure-svg.py`](make-figure-svg.py) and this page by [`make-figure-pages.py`](make-figure-pages.py).
