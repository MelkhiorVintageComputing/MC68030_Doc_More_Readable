# Figure 11-2. Drive Levels and Test Points for AC Specifications

M68040 User's Manual. The source draws this figure as Figure 11-2 (PDF page 334, MC68040), Figure C-11 (PDF page 414, MC68040V/MC68EC040V).

This figure defines how every other AC specification in the section is
measured - the voltage each input is driven to, and the threshold each output delay and
each setup or hold time is taken at. It carries no specification of its own, so there is
nothing to tabulate beside it, and it is reproduced here as its legend and notes rather
than redrawn.

The legend and notes printed under Figure 11-2, verbatim:

**NOTES:**

1. This output timing is applicable to all parameters specified relative to the rising
   edge of the clock.
2. This input timing is applicable to all parameters specified relative to the rising
   edge of the clock.
3. This timing is applicable to all parameters specified relative to the negation of the
   RSTI signal.

**LEGEND:**

- **A.** Maximum output delay specification.
- **B.** Minimum output hold time.
- **C.** Minimum input setup time specification.
- **D.** Minimum input hold time specification.
- **E.** Mode select setup time to RSTI negated.
- **F.** Mode select hold time from RSTI negated.

Appendix C repeats the figure for the MC68040V and MC68EC040V as Figure C-11 (PDF page
414). Appendices A and B do not: the MC68LC040 and MC68EC040 sections refer back to the
MC68040's conventions.
