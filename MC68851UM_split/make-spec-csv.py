#!/usr/bin/env python3
"""Write the electrical-specification CSVs for Section 12 of the MC68851 manual.

The values below were read off 170-400 dpi renderings of PDF pages 245-254;
the scan's OCR text layer was used only as a draft and as a second opinion
(see check-spec-csv.py).  Every cell here has been looked at on the image.

Conventions:
  * an empty min/max cell means the source prints an em dash - the limit is
    not specified, which is not the same as zero;
  * a superscript note letter printed against a value ("60^d") is split off
    into `value_notes` as "<column>=<letter>", so the value columns stay
    numeric;
  * signal names are written without their overbars (the text cannot carry
    them); the "-i"/"-o" suffixes of the source are kept, see note c.
"""
import csv, os, re

HERE = os.path.dirname(os.path.abspath(__file__))

COND = 'VCC = 5.0 Vdc +/- 5%; GND = 0 Vdc; TA = 0 to 70 C'
GRADES = ['f12', 'f16', 'f20']          # MC68851RC12, RC16, RC20
VALUE_COLS = ['%s_%s' % (g, m) for g in GRADES for m in ('min', 'max')]

AC_COLS = (['table', 'pdf_page', 'printed_page', 'num', 'num_note', 'characteristic',
            'symbol', 'mode', 'mode_note', 'unit'] + VALUE_COLS
           + ['value_notes', 'figures', 'condition', 'note'])

# ---------------------------------------------------------------------------
# 12.5 AC ELECTRICAL SPECIFICATIONS - CLOCK INPUT  (printed page 12-3)
# num, characteristic, symbol, unit, RC12 min/max, RC16 min/max, RC20 min/max
CLOCK = [
    ('',     'Frequency of Operation', 'f', 'MHz', '8.0', '12.5', '8.0', '16.67', '10', '20'),
    ('1',    'Cycle Time', 'tcyc', 'ns', '80', '125', '60', '125', '50', '100'),
    ('2, 3', 'Clock Pulse Width', 'tCL, tCH', 'ns', '32', '87', '24', '95', '19', '81'),
    ('4, 5', 'Clock Rise and Fall Time', 'tCr, tCf', 'ns', '', '5', '', '5', '', '5'),
]

# ---------------------------------------------------------------------------
# 12.6 AC ELECTRICAL SPECIFICATIONS - ALL BUS OPERATIONS
# (printed pages 12-4 to 12-8).  Number as printed with its superscript note
# letter after a '^'; mode likewise; the six limits with any superscript
# letter appended; the "Figure Ref." column (12-n); and a note.
P = {248: 4, 249: 5, 250: 6, 251: 7, 252: 8}
BUS = [
    # ---- 12-4 -------------------------------------------------------------
    (248, '6', 'Clock High to FC, Size, RMC, Physical Address, Shared Address Valid '
     '(see Note a)', 'T^b', 'ns', '0 40 0 30 0 25', '3, 4', ''),
    (248, '7', 'Clock High to FC, Size, RMC, Data-Out, Physical Address, Shared '
     'Address High Impedance', 'T', 'ns', '0 40 0 30 0 25', '8', ''),
    (248, '8', 'Clock High to FC, Size, RMC, Physical Address, Shared Address Invalid',
     'T', 'ns', '0 - 0 - 0 -', '3, 4', ''),
    (248, '9', 'Clock Transition to PAS Asserted', 'T', 'ns', '0 35 0 25 0 20', '3, 4', ''),
    (248, '9A^k', 'PAS to DS Assertion (Read) (Skew)', 'T', 'ns',
     '-20 20 -15 15 -10 10', '3', ''),
    (248, '9B', 'Clock Transition to DS Asserted', 'T', 'ns', '0 40 0 30 0 25', '4', ''),
    (248, '11^p', 'FC, Size, RMC, Physical Address, Shared Address Valid to PAS, DS '
     'Asserted', 'T', 'ns', '20 - 15 - 10 -', '3, 4', ''),
    (248, '12', 'Clock Low to PAS Negated', 'T', 'ns', '0 35 0 25 0 20', '3, 4', ''),
    (248, '12A', 'Clock Low to DS Negated', 'T', 'ns', '0 40 0 30 0 25', '3, 4', ''),
    (248, '13', 'PAS, DS Negated to FC, Size, RMC, Physical Address, Shared Address '
     'Invalid (see Note u)', 'T', 'ns', '20 - 15 - 10 -', '3, 4', ''),
    (248, '14', 'PAS, DS (Read) Width Asserted', 'T', 'ns', '120 - 100 - 85 -', '3, 4', ''),
    (248, '14A', 'DS Width Asserted (Write)', 'T', 'ns', '50 - 40 - 35 -', '4', ''),
    (248, '15', 'PAS, DS Width Negated', 'T', 'ns', '50 - 40 - 35 -', '4', ''),
    (248, '16', 'Clock High to PAS, DS, R/W, DBDIS High Impedance', 'T', 'ns',
     '0 40 0 30 0 25', '3', ''),
    (248, '17', 'PAS, DS Negated to R/W Invalid (Read or Write)', 'T', 'ns',
     '20 - 15 - 10 -', '3, 4', ''),
    (248, '18', 'Clock High to R/W High (Read)', 'T', 'ns', '0 40 0 30 0 25', '3',
     'Table 12-1 does not list 18 under R/W; it lists a specification 19, which the '
     'table does not have.'),
    (248, '20', 'Clock High to R/W Low (Write)', 'T', 'ns', '0 40 0 30 0 25', '4', ''),
    (248, '21', 'R/W High to PAS Asserted', 'T', 'ns', '20 - 15 - 10 0', '3',
     'The RC20 column prints a maximum of 0 against a minimum of 10, which cannot both '
     'hold; the RC12 and RC16 columns print an em dash for the maximum. Kept as printed.'),
    (248, '22', 'R/W Low to DS Asserted (Write)', 'T', 'ns', '90 - 75 - 60 -', '4', ''),
    (248, '23', 'Clock High to Data-Out Valid', 'T/O', 'ns', '0 40 0 30 0 25', '4, 9', ''),
    (248, '25', 'DS Negated to Data-Out Invalid', 'T/O', 'ns', '20 - 15 - 10 -', '4, 9', ''),
    (248, '26', 'Data-Out Valid to DS Asserted', 'T', 'ns', '20 - 15 - 10 -', '4', ''),
    (248, '27', 'Data-In Valid to Clock Low (Data Setup)', 'T', 'ns', '10 - 5 - 5 -', '3', ''),
    # ---- 12-5 -------------------------------------------------------------
    (249, '27A', 'BERR-i/HALT-i Asserted to Clock Low (Late BERR/HALT Setup Time) '
     '(see Note c)', 'T', 'ns', '25 60d 20 45d 15 35', '3',
     'Note d, printed against the RC12 and RC16 maxima, is worded for specification '
     '47A only; the RC20 maximum carries no note.'),
    (249, '29', 'DS Negated to Data-In Invalid (Data-In Hold Time)', 'T', 'ns',
     '0 - 0 - 0 -', '3', ''),
    (249, '29A', 'DS Negated to Data-In High Impedance', 'T', 'ns', '0 80 0 60 0 50', '3', ''),
    (249, '31^l', 'DSACKx Asserted to Data-In Valid', 'T', 'ns', '- 60 - 50 - 40', '3', ''),
    (249, '31A^m', 'DSACKx Asserted to DSACKx Valid (Assertion Skew)', 'T', 'ns',
     '- 20 - 15 - 10', '3, 4', ''),
    (249, '32', 'RESET Input Transition Time', 'X', 'Clk Per', '- 2 - 2 - 2', '11', ''),
    (249, '33', 'Clock Low to PBG Asserted', 'X', 'ns', '0 40 0 30 0 25', '8', ''),
    (249, '34', 'Clock Low to PBG Negated', 'X', 'ns', '0 40 0 30 0 25', '8', ''),
    (249, '35A', 'PBR Asserted to PBG Asserted (RMC Not Asserted)', 'T', 'Clk Per',
     '1.5 3.5 1.5 3.5 1.5 3.5', '8', ''),
    (249, '35B', 'PBR Asserted to PBG Asserted (RMC Not Asserted)', 'M', 'Clk Per',
     '1.5 5.5 1.5 5.5 1.5 5.5', '8',
     'Worded identically to 35A, parenthesis included; the two differ only in mode '
     '(T against M) and in the maximum.'),
    (249, '36', 'PBR Negated to PBG Negated (Transient or Spurious Request)', 'X',
     'Clk Per', '1.5 3.5 1.5 3.5 1.5 3.5', '8', ''),
    (249, '37', 'PBGACK Asserted to PBG Negated', 'X', 'Clk Per',
     '1.5 3.5 1.5 3.5 1.5 3.5', '8', ''),
    (249, '39', 'PBG Width Negated', 'X', 'Clk Per', '1.5 - 1.5 - 1.5 -', '8', ''),
    (249, '39A', 'PBG Width Asserted', 'X', 'Clk Per', '1.5 - 1.5 - 1.5 -', '8', ''),
    (249, '40A', 'Clock High to DBDIS Negated (Read)', 'T', 'ns', '0 40 0 30 0 25', '3', ''),
    (249, '40B', 'Clock Low to DBDIS Negated (Write (T)) (Read (O))', 'T/O', 'ns',
     '0 40 0 30 0 25', '4', ''),
    (249, '41A', 'Clock Low to DBDIS Asserted (Read (T)) (Write (O))', 'T/O', 'ns',
     '0 40 0 30 0 25', '3, 9', ''),
    (249, '41B', 'Clock High to DBDIS Asserted (Write)', 'T', 'ns', '0 40 0 30 0 25',
     '4, 9', ''),
    (249, '43', 'PBGACK Negated to PAS, Physical Address Impedance Change (see Note j)',
     'X', 'Clk Per', '0.5 2.5 0.5 2.5 0.5 2.5', '8', ''),
    (249, '44', 'R/W Asserted to DBDIS Negated (Read or Write)', 'T', 'ns',
     '20 - 15 - 10 -', '3, 4', ''),
    (249, '45A', 'DBDIS Width Negated (Read)', 'T', 'ns', '80 - 60 - 50 -', '3', ''),
    (249, '45B^o', 'DBDIS Width Negated (Write)', 'T', 'ns', '160 - 120 - 100 -', '4', ''),
    (249, '46', 'R/W Width Asserted (Read or Write)', 'T', 'ns', '180 - 150 - 125 -', '3, 4', ''),
    (249, '47A', 'Asynchronous Input Setup Time to Sampling Clock Edge', 'T', 'ns',
     '10 60d 5 45d 5 35', '3, 4, 8',
     'The RC20 maximum carries no note d, where the other two do.'),
    (249, '47B', 'PAS, DS Negated to Asynchronous Input Negated', 'T', 'ns',
     '0 100 0 80 0 65', '3, 4', ''),
    (249, '48^n', 'DSACKx-i Asserted to BERR-i/HALT-i Asserted (Late Bus Error or Retry)',
     'T', 'ns', '- 40 - 30 - 25', '3, 4', ''),
    (249, '53', 'Data-Out Hold from Clock High', 'T/O', 'ns', '0 - 0 - 0 -', '4', ''),
    (249, '53A', 'Data-Out Hold from LAS Negated', 'O', 'ns', '0 - 0 - 0 -', '9', ''),
    (249, '55', 'R/W Low to Data Bus Impedance Change', 'T', 'ns', '40 - 30 - 25 -', '4', ''),
    # ---- 12-6 -------------------------------------------------------------
    (250, '56', 'DBDIS Asserted to Data Bus Impedance Change', 'O', 'ns',
     '15 - 15 - 15 -', '9', ''),
    (250, '56A', 'Data Bus Impedance Change to DBDIS Negated', 'O', 'ns',
     '0 - 0 - 0 -', '9', ''),
    (250, '59', 'DBDIS High to R/W Low', 'T', 'ns', '20 - 15 - 10 -', '3', ''),
    (250, '60', 'BERR-i Negated to HALT-i Invalid (Hold Time for Retry)', 'T', 'ns',
     '0 - 0 - 0 -', '3', ''),
    (250, '63', 'DS Negated to DBDIS Asserted (Write)', 'T', 'ns', '20 - 15 - 10 -', '4', ''),
    (250, '64', 'DBDIS Negated to Data Bus Impedance Change (Write)', 'T', 'ns',
     '20 - 15 - 10 -', '4', ''),
    (250, '65', 'Clock Low to LBGACK-o, LBGO Asserted', 'X', 'ns', '0 40 0 30 0 25', '6, 7', ''),
    (250, '66', 'Clock Low to LBGACK-o, LBGO Negated', 'X', 'ns', '0 40 0 30 0 25', '6, 7', ''),
    (250, '67', 'LBGACK-o Asserted to LBRO Negated', 'T', 'ns', '20 60 15 45 10 35', '6', ''),
    (250, '68', 'LBGACK-o Asserted to CLI Asserted', 'T', 'ns', '0 80 0 60 0 50', '6', ''),
    (250, '69', 'CLI Negated to LBGACK-o Negated', 'T', 'ns', '0 80 0 60 0 50', '6', ''),
    (250, '70', 'LBGACK-o Asserted to DBDIS Asserted', 'T', 'ns', '-20 20 -15 15 -10 10',
     '6', ''),
    (250, '71', 'LBGI Asserted to LBGO Asserted', 'X', 'Clk Per',
     '1.5 12.5h 1.5 12.5h 1.5 12.5h', '7', ''),
    (250, '72', 'LBRI Negated to LBGO Negated', 'X', 'Clk Per', '1.5 3.5 1.5 3.5 1.5 3.5',
     '7', ''),
    (250, '73', 'LBGO Width Asserted', 'X', 'ns', '40 - 30 - 25 -', '7', ''),
    (250, '74', 'LBGO Width Negated', 'X', 'ns', '40 - 30 - 25 -', '7', ''),
    (250, '75', 'LBGI Negated to LBGO Negated', 'X', 'Clk Per', '1.5 3.5 1.5 3.5 1.5 3.5',
     '7', ''),
    (250, '77', 'LBGI Asserted to LBGACK-o Asserted', 'T', 'Clk Per',
     '1.5 3.5 1.5 3.5 1.5 3.5', '6', ''),
    (250, '79', 'RESET Width Asserted (VCC Active and Stable)', 'X', 'Clk Per',
     '512 - 512 - 512 -', '11', ''),
    (250, '79A', 'RESET Width Asserted (VCC Stable > 512 Clocks)', 'X', 'Clk Per',
     '10 - 10 - 10 -', '11', ''),
    (250, '80', 'RESET Asserted to Bus Control Signals Negated (VCC Active and Stable)',
     'X', 'Clk Per', '0 4 0 4 0 4', '11', ''),
    (250, '81', 'RESET Negated to LAS Asserted', 'X', 'Clk Per', '4 - 4 - 4 -', '11', ''),
    (250, '82', 'RESET Negated to Mode Select Data Invalid (Hold)', 'X', 'ns',
     '0 - 0 - 0 -', '11', ''),
    (250, '83', 'Mode Select Data Valid to RESET Negated (Setup)', 'X', 'Clk Per',
     '2 - 2 - 2 0', '11',
     'The RC20 column prints a maximum of 0 against a minimum of 2, which cannot both '
     'hold; the RC12 and RC16 columns print an em dash for the maximum. Kept as printed.'),
    (250, '84', 'Clock Transition to HALT/BERR/LBRO Asserted (Logical Master Relinquish '
     'and Retry)', 'M', 'ns', '0 40 0 30 0 25', '5', ''),
    (250, '86A', 'LAS Asserted to HALT/BERR/LBRO Asserted (Logical Master Relinquish and '
     'Retry)', 'MS', 'Clk Per', '0.5 1.5g 0.5 1.5g 0.5 1.5g', '6', ''),
    (250, '86B', 'LAS Asserted to HALT/BERR/LBRO Asserted (Logical Master Relinquish and '
     'Retry)', 'MA', 'Clk Per', '0.5 3.0f 0.5 3.0f 0.5 3.0f', '6',
     'The RC20 minimum is printed ".5".'),
    (250, '89', 'HALT Negated to LBGACK-o Asserted', 'M', 'ns', '20 60 15 45 10 35', '6', ''),
    # ---- 12-7 -------------------------------------------------------------
    (251, '90', 'LAS Negated to BERR-o Negated (Termination of Relinquish and Retry)',
     'M', 'ns', '0 40 0 30 0 25', '6', ''),
    (251, '91', 'Logical Address, FC, RMC, R/W Valid to Clock High (Setup)', 'MS/OS',
     'ns', '40 - 30 - 25 -', '5', ''),
    (251, '92A', 'Logical Address, FC, RMC, R/W, Valid to LAS Asserted', 'MS/OS', 'ns',
     '20 - 15 - 10 -', '5, 9, 10', ''),
    (251, '92B', 'Logical Address, FC, RMC, R/W Valid to LAS Asserted', 'MA/OA', 'ns',
     '0 - 0 - 0 -', '7, 9, 10', ''),
    (251, '93A', 'LAS Negated to Logical Address, FC, RMC, R/W Invalid (Synch Mode)',
     'MS/OS', 'ns', '20 - 15 - 10 -', '5, 9, 10', ''),
    (251, '93B', 'LAS Negated to Logical Address, FC, RMC, R/W Invalid (Asynch Mode)',
     'MA/OA', 'ns', '0 - 0 - 0 -', '7, 9, 10', ''),
    (251, '95', 'Logical Address Valid to Physical Address Valid (Translation Cache Hit '
     'or CPU Space Cycle)', 'M', 'ns', '0 50s 0 45s 0 38', '5, 7, 9, 10',
     'Note s says the limit "can be reduced to 35 ns or 50 ns at 16.67 and 12.5 MHz, '
     'respectively"; 50 ns is the unreduced 12.5 MHz limit already printed.'),
    (251, '96', 'Size, Shared Address Valid to LAS Asserted (Access to MC68851 Register)',
     'OS', 'ns', '20 - 15 - 10 -', '9, 10', ''),
    (251, '97', 'LAS Negated to Size, Shared Address Invalid (Access to MC68851 Register)',
     'OS', 'ns', '20 - 15 - 10 -', '9, 10', ''),
    (251, '100', 'LAS Asserted to Clock Low (Setup Time)', 'MS', 'ns', '40 - 30 - 25 -',
     '5', ''),
    (251, '103', 'LAS Width Asserted', 'M', 'Clk Per', '1.5 - 1.5 - 1.5 -', '5, 7', ''),
    (251, '104', 'LAS, DS Width Negated', 'MS', 'Clk Per', '0.5 - 0.5 - 0.5 -', '5', ''),
    (251, '104A', 'LAS, DS Width Negated', 'MA', 'ns', '30 - 20 - 10 -', '7', ''),
    (251, '105', 'ASYNC Asserted to LAS, DS Asserted', 'M', 'Clk Per', '1.5 - 1.5 - 1.5 -',
     '7', ''),
    (251, '106', 'LAS, DS Negated to ASYNCH Negated', 'M', 'ns', '0 - 0 - 0 -', '5, 7', ''),
    (251, '107', 'ASYNCH Negated to LAS, DS Asserted (for Synchronous Next Cycle)', 'M',
     'Clk Per', '1.5 - 1.5 - 1.5 -', '5', ''),
    (251, '108', 'Data Valid to DS Asserted (Write Setup Time to MC68851)', 'O', 'ns',
     '0 - 0 - 0 -', '10', ''),
    (251, '109A', 'DS Negated to Data Invalid (Write Hold Time to MC68851)', 'O', 'ns',
     '0 - 0 - 0 -', '10', ''),
    (251, '109B', 'LAS Negated to Data High Impedance', 'O', 'ns', '0 80 0 60 0 50', '10', ''),
    (251, '110', 'DSACKx-o Asserted to DSACKy-o Valid', 'O', 'ns', '0 20r 0 15r 0 10r',
     '9, 10', ''),
    (251, '111', 'Clock High to DSACKx-o Asserted', 'O', 'ns', '0 40 0 30 0 25', '9, 10', ''),
    (251, '112A', 'LAS Asserted to DSACKx-o Asserted', 'OS', 'Clk Per', '2.0 23 2.0 23 2.0 23',
     '9, 10', 'The maximum is printed 23 clock periods in all three columns.'),
    (251, '112B', 'LAS Asserted to DSACKx-o Asserted', 'OA', 'Clk Per', '2.0 26 2.0 26 2.0 26',
     '9, 10', 'The maximum is printed 26 clock periods in all three columns.'),
    (251, '113', 'LAS Negated to DSACKx-o, BERR-o Negated', 'O', 'ns', '0 40 0 30 0 25',
     '9, 10', ''),
    (251, '114', 'LAS Negated to DSACKx-o, BERR-o High Impedance', 'O', 'ns',
     '0 60 0 40 0 30', '9', ''),
    (251, '115', 'Clock Low to PAS Asserted', 'MS', 'ns', '0e 35e 0e 25e 0e 20e', '5', ''),
    (251, '116', 'Clock Transition (Rising or Falling Edge) to PAS Asserted', 'M', 'ns',
     '0e 35e 0e 25e 0e 20e', '5, 7', ''),
    (251, '116A', 'Clock Low to CLI Asserted', 'M', 'ns', '0e 40e 0e 30e 0e 25e', '5, 9', ''),
    # ---- 12-8 -------------------------------------------------------------
    (252, '117', 'LAS Asserted to PAS Asserted (Synchronous Translation with ATC Hit)',
     'MS', 'Clk Per', '0.5g 1.5g 0.5g 1.5g 0.5g 1.5g', '5', ''),
    (252, '118', 'LAS Negated to PAS Negated', 'M', 'ns', '0 20 0 15 0 10', '5, 7', ''),
    (252, '119', 'Physical Address Valid to PAS Asserted', 'M', 'ns', '20 - 15 - 10 -', '5', ''),
    (252, '120A', 'PAS Negated to Physical Address Invalid', 'MS', 'ns', '15 - 10 - 10 -',
     '7', ''),
    (252, '120B', 'PAS Negated to Physical Address Invalid', 'MA', 'ns', '0 - 0 - 0 -', '7', ''),
    (252, '121', 'LAS Asserted to PAS Asserted (Asynchronous Operation Only)', 'M',
     'Clk Per', '0.5f 3.0i 0.5f 3.0i 0.5f 3.0i', '7', ''),
    (252, '122', 'LAS Negated to PAS High Impedance (PBR Asserted by Alternate Physical '
     'Master)', 'M', 'ns', '- 80 - 60 - 50', '5, 8', ''),
    (252, '123', 'Physical Address Valid to CLI Asserted (CPU Space Cycle Not Accessing '
     'MC68851)', 'M', 'ns', '20 - 15 - 10 -', '9, 10', ''),
    (252, '124A', 'LAS Asserted to CLI Asserted (CPU Space Cycle Not Accessing MC68851)',
     'MA', 'Clk Per', '0.5v 3.0v 0.5v 3.0v 0.5v 3.0v', '9, 10', ''),
    (252, '124B', 'LAS Asserted to CLI Asserted (CPU Space Cycle Not Accessing MC68851)',
     'MS', 'Clk Per', '0.5v 1.5v 0.5v 1.5v 0.5v 1.5v', '9, 10', ''),
    (252, '126', 'LAS Negated to CLI Negated (CPU Space Cycle Not Accessing MC68851)', 'M',
     'ns', '0 40 0 30 0 25', '9, 10', ''),
    (252, '127', 'CLI Negated to Physical Address Invalid (CPU Space Cycle Not Accessing '
     'MC68851)', 'MS', 'ns', '10 - 5 - 5 -', '9, 10', ''),
    (252, '128', 'PAS Asserted to CLI Asserted (Not CPU Space Access)', 'M', 'ns',
     '- 20 - 15 - 10', '5', ''),
    (252, '129', 'PAS Negated CLI Negated (Not CPU Space Access)', 'M', 'ns',
     '5 40 5 30 5 25', '5', 'Printed without the "to": "PAS Negated CLI Negated".'),
]

# ---------------------------------------------------------------------------
# The notes printed after the table (printed pages 12-8 and 12-9).  There is
# no note t; q is defined but no row refers to it.
NOTES = [
    ('a', "In this specification the terms 'high', 'low', 'asserted', 'negated', 'valid', "
          "and 'invalid' are used frequently to describe a signal state. For inputs to the "
          "MC68851, 'high' indicates that the signal conforms to the VIH voltage "
          "specification while 'low' indicates that the VIL specification is satisfied. "
          "Similarly, a MC68851 output is 'high' if it conforms to the VOH specification and "
          "'low' if it conforms to the VOL parameter. An active low input (output) is "
          "asserted if it satisfies the respective VIL (VOL) requirements and negated if it "
          "satisfies the VIH (VOH) specification. A signal is 'valid' if it conforms to "
          "either the voltage high or the voltage low specifications and is an appropriate "
          "value for the current operation (for example, R/W should output a valid low "
          "during an MC68851 initiated write cycle). A signal is 'invalid' if it either does "
          "not conform to the VH or VL specifications or is an inappropriate value for the "
          "current operation as above."),
    ('b', "In order to better understand the parameters given, a 'mode' identification is "
          "included with each specification: X indicates that this specification is valid "
          "in any operating mode whatever; T indicates that the MC68851 is the current bus "
          "master and is performing a table walk operation; M indicates that the MC68851 is "
          "mapping translations for the current bus master with the designation MS "
          "indicating that the master is operating synchronously with the MC68851, MA "
          "indicating an asynchronous master, and MX indicating that the parameter is valid "
          "for any type of logical master; O indicates that the parameter is valid for "
          "operations which access the internal registers of the MC68851."),
    ('c', "Due to the numerous MC68851 signals that are used as inputs in one operating mode "
          "and as outputs in another, some attempt has been made to clarify whether a "
          "particular signal is acting as an input or as an output in cases where ambiguity "
          "is possible. The suffix \"-o\" indicates that the signal is an output of the "
          "MC68851 while the suffix \"-i\" indicates that this signal is acting as an input "
          "to the MC68851."),
    ('d', "The maximum value for parameter #47A is specified in order that the system "
          "designer may deterministically identify the clock edge on which an asynchronous "
          "input to the MC68851 will be recognized. Any signal that meets the minimum "
          "specified setup time to an appropriate clock edge (rising/falling) for that "
          "signal to be recognized on, and does not exceed the maximum time, is guaranteed "
          "to be recognized as asserted on that edge. Signals that do not meet the minimum "
          "setup time may or may not be recognized; signals that exceed the maximum "
          "specified setup time may be recognized on the previous rising/falling clock edge."),
    ('e', "The actual assertion delay from the low-going clock edge that causes the "
          "strobe(s) to assert includes the time specified in the parameter plus any "
          "additional delay specified on D3/D4 during MC68851 configuration at RESET."),
    ('f', "The actual assertion delay from the assertion of LAS when mapping in the "
          "asynchronous mode is the time specified in the parameter plus any additional "
          "delay specified on D3/D4 during MC68851 configuration at RESET."),
    ('g', "The actual assertion delay from the assertion of LAS is the time specified in the "
          "parameter plus any additional delay specified on D3/D4 during MC68851 "
          "configuration at RESET. This specification has a range of one clock period in "
          "order to allow for cases in which the CPU exhibits a best-case (minimum) "
          "assertion delay for the LAS signal relative to the clock while the MC68851 PAS or "
          "CLI outputs exhibit worst-case (maximum) assertion delays. When operating in the "
          "synchronous translation mode, the MC68851 asserts PAS (CLI) on the falling edge "
          "of the clock (plus additional specified delay) one clock period after the CPU "
          "drives LAS."),
    ('h', "The worst case assertion delay for this specification can be reduced to 5.5 "
          "clock periods if the early processing startup mode of operation is disabled "
          "(refer to 4.1.2.5 EARLY PROCESSING STARTUP (D6))."),
    ('i', "This maximum can be reduced to 2.5 clock periods if the logical address strobe "
          "(LAS) high time (negated period) is one clock period or greater."),
    ('j', "This specification also applies to the signals A0-A7, FC0-FC3, SIZ0-SIZ1, and "
          "RMC if the MC68851 is awaiting the negation of PBGACK to initiate or complete a "
          "table search operation."),
    ('k', "This number can be reduced to +/-5 nanoseconds if the strobes have equal load."),
    ('l', "If the asynchronous setup time (#47) requirements are satisfied, the DSACKx low "
          "to data setup (#31) and DSACKx low to BERR low setup time (#48) can be ignored. "
          "The data must only satisfy the data-in to clock low setup time (#27) for the "
          "following clock cycle. BERR must only satisfy the late BERR low to clock low "
          "setup time (#27A) for the following clock cycle."),
    ('m', "This parameter specifies the maximum allowable skew between DSACK0 to DSACK1 "
          "asserted or DSACK1 to DSACK0 asserted. Specification #47 must be met by either "
          "DSACK0 or DSACK1."),
    ('n', "In the absence of DSACKx, BERR is an asynchronous input using the asynchronous "
          "input setup time (#47)."),
    ('o', "DBDIS may stay asserted on consecutive write cycles (e.g., a retry of an MC68851 "
          "write operation)."),
    ('p', "Actual value depends on the clock input waveform."),
    ('q', "This number can be reduced to 5 nanoseconds if CLI and PAS have equal loading."),
    ('r', "This specification is valid only if the loading of the DSACKx outputs are equal "
          "(+/-50 pF)."),
    ('s', "This specification can be reduced to 35 ns or 50 ns at 16.67 and 12.5 MHz, "
          "respectively for those bits of the logical address that are not translated by "
          "the MC68851. This includes all bits of the logical address if the MC68851 "
          "translation mechanism is disabled, and all bits, LAn, of the logical address "
          "(page size 2^m) such that n <= m."),
    ('u', "This specification also applies to the signals A0-A7, FC0-FC3, and SIZ0-SIZ1 if "
          "the MC68851 is granting physical bus mastership to an alternate device during a "
          "table search operation."),
    ('v', "The actual assertion delay from the assertion of LAS is the time specified in the "
          "parameter plus a delay derived from the RESET configuration. Although the RESET "
          "configuration allows additional strobe delay in half clock increments, CLI will "
          "always be asserted relative to the falling edge of the clock and so can only be "
          "delayed by full clock increments. Therefore, if one or two 1/2 clock delay(s) is "
          "(are) specified in the RESET configuration, then CLI assertion will be delayed by "
          "one full clock."),
]

# ---------------------------------------------------------------------------
# Table 12-1, AC Electrical Specifications Reference Summary (printed 12-10)
REFERENCE = [
    ('Logical Address Bus', 'LA8-LA31', '91, 92A, 92B, 93A, 93B, 95'),
    ('Physical Address Bus', 'PA8-PA31', '6, 7, 8, 11, 13, 43, 95, 119, 120A, 120B, 123, 127'),
    ('Shared Address Bus', 'A0-A7', '6, 7, 8, 11, 13, 43, 96, 97'),
    ('Function Codes', 'FC0-FC3', '6, 7, 8, 11, 13, 43, 91, 92A, 92B, 93A, 93B'),
    ('Data Bus', 'D0-D31', '7, 23, 25, 26, 27, 29, 29A, 31, 53, 56A, 64, 82, 83, 108, '
     '109A, 109B'),
    ('Size', 'SIZ0-SIZ1', '6, 7, 8, 11, 13, 43, 96, 97'),
    ('Cache Load Inhibit', 'CLI', '68, 69, 116, 123, 124A, 124B, 126, 127, 128, 129'),
    ('Asynchronous Control', 'ASYNC', '105, 106, 107'),
    ('Read-Modify-Write Cycle', 'RMC', '6, 7, 8, 11, 13, 43, 91, 92A, 92B, 93A, 93B'),
    ('Logical Address Strobe', 'LAS', '81, 86A, 86B, 90, 92A, 92B, 93A, 93B, 96, 97, 100, '
     '103, 104, 104A, 105, 106, 107, 112A, 112B, 113, 117, 118, 121, 122, 124A, 124B, 126'),
    ('Physical Address Strobe', 'PAS', '9, 9A, 9B, 11, 12, 12A, 13, 14, 15, 16, 17, 21, 43, '
     '47B, 115, 116, 117, 118, 119, 120A, 120B, 121, 122, 128, 129'),
    ('Data Strobe', 'DS', '9A, 13, 14, 14A, 15, 16, 17, 22, 25, 26, 29, 29A, 47B, 63, 104, '
     '104A, 108, 109A, 109B'),
    ('Read/Write', 'R/W', '16, 19, 20, 22, 44, 46, 55, 59, 91, 92A, 92B, 93A, 93B'),
    ('Data Transfer and Size Acknowledge', 'DSACK0-DSACK1', '31, 31A, 47A, 48, 110, 111, '
     '112A, 112B, 113, 114'),
    ('Data Bus Disable', 'DBDIS', '16, 40A, 40B, 41A, 41B, 44, 45A, 45B, 56, 56A, 59, 63, 64'),
    ('Bus Error', 'BERR', '27A, 47A, 48, 60, 84, 86A, 86B, 90, 113, 114'),
    ('Halt', 'HALT', '27A, 47A, 48, 60, 84, 86A, 86B, 89'),
    ('Reset', 'RESET', '32, 47A, 79, 79A, 80, 81, 82, 83'),
    ('Physical Bus Request', 'PBR', '35A, 35B, 36, 47A'),
    ('Physical Bus Grant', 'PBG', '33, 34, 35A, 35B, 36, 37, 39, 39A'),
    ('Physical Bus Grant Acknowledge', 'PBGACK', '37, 43, 47A'),
    ('Logical Bus Request In', 'LBRI', '72, 47A'),
    ('Logical Bus Request Out', 'LBRO', '67, 84, 86A, 86B'),
    ('Logical Bus Grant In', 'LBGI', '47A, 71, 75, 77'),
    ('Logical Bus Grant Out', 'LBGO', '65, 66, 71, 72, 73, 74, 75'),
    ('Logical Bus Grant Acknowledge', 'LBGACK', '47A, 65, 66, 67, 68, 69, 70, 77, 89'),
    ('Clock', 'CLK', '1, 2, 3, 4, 5'),
    ('Power Supply', 'VCC', 'DC Only'),
    ('Ground', 'GND', 'DC Only'),
]

# ---------------------------------------------------------------------------
# 12.1 maximum ratings, 12.2 thermal characteristics (printed 12-1) and 12.4
# DC electrical characteristics (printed 12-2).
# (section, pdf, printed, characteristic, condition, signals, symbol, min, max, unit, note)
DC = [
    ('12.1', 245, '12-1', 'Supply Voltage', '', '', 'VCC', '-0.3', '+7.0', 'V', ''),
    ('12.1', 245, '12-1', 'Input Voltage', '', '', 'Vin', '-0.5', '+7.0', 'V', ''),
    ('12.1', 245, '12-1', 'Operating Temperature', '', '', 'TA', '0', '70', 'C', ''),
    ('12.1', 245, '12-1', 'Storage Temperature', '', '', 'Tstg', '-55', '+150', 'C', ''),
    ('12.2', 245, '12-1', 'Thermal Resistance - Ceramic, Junction to Ambient', '', '',
     'thetaJA', '', '30', 'C/W', 'Marked *Estimated; a single value, not a limit. The '
     'table heads its unit column "Rating".'),
    ('12.2', 245, '12-1', 'Thermal Resistance - Ceramic, Junction to Case', '', '',
     'thetaJC', '', '15', 'C/W', 'Marked *Estimated; a single value, not a limit.'),
    ('12.4', 246, '12-2', 'Input High Voltage', '', '', 'VIH', '2.0', 'VCC', 'V',
     'Max is the symbol VCC, not a number.'),
    ('12.4', 246, '12-2', 'Input Low Voltage', '', '', 'VIL', 'GND-0.5', '0.8', 'V',
     'Min is symbolic: GND minus 0.5 V.'),
    ('12.4', 246, '12-2', 'Input Leakage Current', '@ 5.25 V',
     'CLK, RESET, LA8-LA31, LAS, LBRI, LBGI, PBR, PBGACK, ASYNC', 'Iin', '', '10', 'uA', ''),
    ('12.4', 246, '12-2', 'Hi-Z (Off-State) Input Current', '@ 2.4 V/0.4 V',
     'DSACK0, DSACK1, D0-D31, FC0-FC3, SIZ0-SIZ1, PAS, DS, R/W, RMC, BERR, HALT, LBGACK',
     'ITSI', '', '20', 'uA', ''),
    ('12.4', 246, '12-2', 'Output High Voltage', 'IOH = -400 uA',
     'A0-A7, DSACK0, DSACK1, D0-D31, FC0-FC3, SIZ0-SIZ1, PAS, DS, R/W, RMC, BERR, HALT, '
     'LBGACK, PA8-PA31, DBDIS, LBRO, LBGO, PBG, CLI', 'VOH', '2.4', '', 'V', ''),
    ('12.4', 246, '12-2', 'Output Low Voltage', 'IOL = 5.3 mA',
     'DSACK0, DSACK1, HALT, PAS, DS, R/W, RMC, BERR, LBGACK, DBDIS, LBRO, LBGO, PGB, CLI',
     'VOL', '', '0.5', 'V', 'The signal list prints "PGB" for PBG.'),
    ('12.4', 246, '12-2', 'Output Low Voltage', 'IOL = 3.2 mA',
     'D0-D31, A0-A7, FC0-FC3, SIZ0-SIZ1, PA8-PA31', 'VOL', '', '0.5', 'V', ''),
    ('12.4', 246, '12-2', 'Power Dissipation', '', '', 'PD', '', '1.50', 'W', ''),
    ('12.4', 246, '12-2', 'Capacitance', 'Vin = 0, TA = 25 C, f = 1 MHz', '', 'Cin', '',
     '20', 'pF', 'Periodically sampled rather than 100% tested.'),
]


def split_note(tok):
    """'60d' -> ('60', 'd'); '-' -> ('', ''); '.5' stays '.5'."""
    if tok == '-':
        return '', ''
    m = re.fullmatch(r'(-?\d*\.?\d+)([a-z]?)', tok)
    assert m, tok
    return m.group(1), m.group(2)


def bus_rows():
    rows = []
    for pdf, num, char, mode, unit, vals, figs, note in BUS:
        num, _, nnote = num.partition('^')
        mode, _, mnote = mode.partition('^')
        toks = vals.split()
        assert len(toks) == 6, (num, vals)
        values, vnotes = [], []
        for col, tok in zip(VALUE_COLS, toks):
            v, n = split_note(tok)
            values.append(v)
            if n:
                vnotes.append('%s=%s' % (col, n))
        rows.append(['bus', pdf, '12-%d' % P[pdf], num, nnote, char, '', mode, mnote, unit]
                    + values + [' '.join(vnotes), figs, COND, note])
    return rows


def write_ac():
    rows = []
    for num, char, sym, unit, *vals in CLOCK:
        rows.append(['clock', 247, '12-3', num, '', char, sym, '', '', unit] + list(vals)
                    + ['', '2', COND, ''])
    rows += bus_rows()
    p = os.path.join(HERE, 'ac-electrical-specifications.csv')
    with open(p, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(AC_COLS)
        w.writerows(rows)
    nvals = sum(1 for r in rows for c in r[10:16] if c)
    print('%-38s %d rows, %d values' % (os.path.basename(p), len(rows), nvals))
    return rows


def write_notes(rows):
    used = {}
    for r in rows:
        d = dict(zip(AC_COLS, r))
        for letter in [d['num_note'], d['mode_note']] + [
                x.split('=')[1] for x in d['value_notes'].split()] + re.findall(
                r'\(see Note ([a-z])\)', d['characteristic']):
            if letter:
                used.setdefault(letter, [])
                if d['num'] not in used[letter]:
                    used[letter].append(d['num'])
    p = os.path.join(HERE, 'ac-table-notes.csv')
    with open(p, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['marker', 'used_by', 'text'])
        for letter, text in NOTES:
            w.writerow([letter, ', '.join(used.get(letter, [])), text])
    print('%-38s %d notes' % (os.path.basename(p), len(NOTES)))


def write_reference():
    p = os.path.join(HERE, 'table-12-1-reference-summary.csv')
    with open(p, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['signal_function', 'signal_name', 'specifications'])
        w.writerows(REFERENCE)
    print('%-38s %d rows' % (os.path.basename(p), len(REFERENCE)))


def write_dc():
    p = os.path.join(HERE, 'dc-electrical-specifications.csv')
    with open(p, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['section', 'pdf_page', 'printed_page', 'characteristic', 'condition',
                    'signals', 'symbol', 'min', 'max', 'unit', 'note'])
        w.writerows(DC)
    print('%-38s %d rows' % (os.path.basename(p), len(DC)))


if __name__ == '__main__':
    write_notes(write_ac())
    write_reference()
    write_dc()
