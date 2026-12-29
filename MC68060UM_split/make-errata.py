#!/usr/bin/env python3
"""Attach Motorola's published errata to the part PDFs, and list them in README.md.

Two documents correct the manual after the fact:

  * "68060 ERRATA Rev 4.0 - 10/18/96" (MC68060DE.pdf), twelve pages: a table
    of which production mask sets carry which item, then 22 items that are
    faults of particular mask sets - integer (I), floating point (F),
    exception (E), hardware (H), JTAG (J), parametric (P) and general (G) -
    and 17 "Spec Changes" (S) that apply to every mask set because the
    specification, not the silicon, is what changed;
  * "Addendum to MC68060 User Manual" (MC68060UMAD/AD, 25 March 1998,
    Revision 0.1), whose one item withdraws the 208-pin CQFP package.

Neither is in this repository, for the same reason the manual is not. Their
text is read from them at run time and carried into the parts verbatim: each
item becomes a sticky-note annotation on every page it concerns, placed at
the left margin beside the heading, caption or table row it is about, and its
entry in README.md is regenerated between two marker comments.

The errata sheet is laid out with code sequences, bit diagrams and an ASCII
timing diagram, so its text is taken from pdftotext -layout and kept line
for line rather than reflowed.

The errata sheet predates this edition of the manual - whose Section 12 was
replaced to add the 75 MHz parts - and refers to the specification tables as
"the data book". Some of its corrections are therefore already printed here
and some are not; the remark carried with each target says which. The
numeric ones are applied in ac-electrical-specifications.csv and listed in
errata-corrections.csv by make-spec-csv.py, which reads the same remarks'
conclusions from its own table, not from here.

Annotations written by this script carry the author AUTHOR. Any already
present with that author are removed first, so running it twice changes
nothing, and running split-mc68060um.py (which rebuilds the parts) and then
this restores them.
"""
import hashlib
import importlib.util
import json
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ERRATA = os.path.join(ROOT, 'MC68060DE.pdf')
ADDENDUM = os.path.join(ROOT, 'MC68060UMAD.pdf')
README = os.path.join(HERE, 'README.md')

SHA256 = {
    ERRATA: '8d396ab5ef7757dfeec84b61ed7ad96e92a1339da59949be6bb90257961f046f',
    ADDENDUM: '7d43c762f49a3ad3b0856e7425432c44ebd199de0ae619d1b3342429ba91b91a',
}

AUTHOR = 'Published errata (make-errata.py)'
BEGIN = '<!-- make-errata.py: begin -->'
END = '<!-- make-errata.py: end -->'

ERRATA_NAME = '68060 Errata Rev 4.0 (10/18/96)'
ADDENDUM_NAME = 'Addendum to MC68060 User Manual (MC68060UMAD/AD, 25 March 1998)'

_spec = importlib.util.spec_from_file_location(
    'split', os.path.join(HERE, 'split-mc68060um.py'))
split = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(split)
PARTS = split.PARTS


# ------------------------------------------------------ the errata sheet ----
FOOTER = re.compile(r'^10/18/96 - Rev 4\.0\s+©')
ITEM = re.compile(r'^\s*([IFEHJPGS]\d{1,2}[ab]?)\s*-\s*(.*)$')
HEADINGS = ('Integer Instruction Processing', 'Floating Point Instruction Processing',
            'Exception Processing', 'Hardware', 'JTAG', 'Parametric',
            'General Information',
            'Spec Changes (These anomalies will NOT be changed in future mask sets)')


def layout_text(path):
    return subprocess.run(['pdftotext', '-layout', path, '-'], capture_output=True,
                          text=True, check=True).stdout


def read_errata():
    """{id: (heading, text)}, the text dedented but otherwise as laid out."""
    lines = layout_text(ERRATA).split('\n')
    start = next(i for i, l in enumerate(lines) if l.strip() == HEADINGS[0]
                 or l.strip() == '\f' + HEADINGS[0] or l.endswith(HEADINGS[0]))
    stop = next(i for i, l in enumerate(lines) if '060 Errata Change History' in l)
    items, order, cur, heading = {}, [], None, None
    for line in lines[start:stop]:
        line = line.replace('\f', '').rstrip()
        if FOOTER.match(line):
            continue
        if line.strip() in HEADINGS:
            heading, cur = line.strip(), None
            continue
        m = ITEM.match(line)
        if m:
            cur = m.group(1)
            order.append(cur)
            # The first line's text starts where its continuation lines do.
            indent = len(line) - len(line.lstrip()) + len(m.group(1)) + 3
            items[cur] = [heading, [' ' * indent + m.group(2)], indent]
        elif cur is not None:
            items[cur][1].append(line)
    out = {}
    for key in order:
        heading, body, first = items[key]
        while body and not body[-1].strip():
            body.pop()
        # Dedent to the text column of the item's first line. F6 sets a few
        # fragments at the left margin of the page; they lose only their
        # own indentation.
        cut = min(first, min(len(l) - len(l.lstrip()) for l in body[1:]
                             if l.strip() and len(l) - len(l.lstrip()) > 3)
                  if len(body) > 1 else first)
        text, blank = [], False
        for l in body:
            if not l.strip():
                if not blank and text:
                    text.append('')
                blank = True
            else:
                text.append(l[min(cut, len(l) - len(l.lstrip())):])
                blank = False
        out[key] = (heading, '\n'.join(text))
    want = (['I11', 'I12a', 'I12b'] + ['I%d' % i for i in range(13, 17)]
            + ['F5', 'F6', 'E2', 'H4', 'H5', 'H6', 'J2', 'J3', 'J4',
               'P4', 'P9', 'P12', 'P13', 'G3', 'G4', 'S1a', 'S1b']
            + ['S%d' % i for i in range(2, 15)])
    assert order == want, order
    return out


def read_masks():
    """{id: [(mask set, parts)]} from the table on the first page."""
    page = layout_text(ERRATA).split('\f')[0].split('\n')
    h = next(i for i, l in enumerate(page) if l.strip().startswith('Errata #'))
    cols = [(m.start() + len(m.group()) / 2, m.group())
            for m in re.finditer(r'\b\d[A-Z]\d\d[A-Z]\b', page[h])]
    assert [c[1] for c in cols] == ['1F43G', '1G65V', '2G59Y', '0E41J'], cols
    parts = {c[1]: [] for c in cols}
    for line in page[h - 3:h]:
        for m in re.finditer(r'68(?:LC|EC)?060', line):
            x = m.start() + len(m.group()) / 2
            near = min(cols, key=lambda c: abs(c[0] - x))
            assert abs(near[0] - x) < 6, (line, m.group())
            parts[near[1]].append('MC' + m.group())
    table = {}
    for line in page[h + 1:]:
        m = re.match(r'^\s*([IFEHJPG]\d{1,2}[ab]?)\s', line)
        if not m:
            if table:
                break
            continue
        marks = {}
        for t in re.finditer(r'\bX\b|N/A', line):
            x = t.start() + len(t.group()) / 2
            near = min(cols, key=lambda c: abs(c[0] - x))
            assert abs(near[0] - x) < 6, (line, t.group())
            marks[near[1]] = t.group()
        table[m.group(1)] = [(c, parts[c]) for _, c in cols if marks.get(c) == 'X']
    assert len(table) == 22, sorted(table)
    return table, parts


def read_addendum():
    text = subprocess.run(['pdftotext', ADDENDUM, '-'], capture_output=True,
                          text=True, check=True).stdout
    m = re.search(r'Changes in package offering:\s*(.*?MC68LC060\.)', text, re.S)
    return {'AD1': ('Changes in package offering',
                    re.sub(r'\s+', ' ', m.group(1)).strip())}


# ----------------------------------------------------------- the targets ----
# (item keys, short title of this repository's, targets). Each target is
# (PDF page of the whole manual, pattern matching one line there, remark or
# None).
BEFORE_75MHZ = ('The errata sheet is dated October 1996 and speaks of 50 MHz and '
             '66 MHz parts only; the 75 MHz columns are later than it.')
ITEMS = [
    (['I11'], 'MOVE An,USP at the target of a mispredicted branch', [
        (43, r'^MOVE USP$', None),
        (303, r'^MOVE USP$', None),
    ]),
    (['I12a'], 'FBcc pre-instruction exception during an instruction-side '
     'table search corrupts a descriptor', [
        (88, r'^4\.2\.5 Table Search Accesses', None),
    ]),
    (['I12b'], 'Operand-pipeline fault during a locked instruction-side '
     'table search drives undefined bus values', [
        (88, r'^4\.2\.5 Table Search Accesses', None),
        (159, r'^7\.4 BUS CONTROL REGISTER', None),
    ]),
    (['I13'], 'TRAPcc paired with an operand read: the read is not cancelled', [
        (44, r'<200:^TRAPcc$', None),
        (159, r'^7\.4 BUS CONTROL REGISTER', None),
    ]),
    (['I14', 'I15'], 'Store/load bypass: stale or internal data; workaround '
     'sets PCR bit 5', [
        (69, r'^Bits 6–2—Reserved',
         'This page marks bits 6–2 reserved and says they must always be '
         'zero. The errata sheet\'s workaround for I14 and I15 sets bit 5, '
         'which on mask sets 1F43G and 1G65V disables the store/load bypass; '
         'the manual does not document the bit.'),
        (324, r'^11\.1\.2\.1\.1 Processor Configuration Register', None),
    ]),
    (['I16'], 'Memory indirect modes with word base and long outer '
     'displacement', [
        (39, r'^Memory Indirect$', None),
        (310, r'^10\.4 EFFECTIVE ADDRESS CALCULATION TIMES', None),
    ]),
    (['F5'], 'FMOVE.P with a dynamic k-factor sets OVFL, AOVFL and AINEX', [
        (145, r'^For FMOVE OUT with the format P', None),
    ]),
    (['F6'], 'Five-instruction FP sequence forwards the wrong address register', [
        (297, r'^10\.1 SUPERSCALAR OPERAND EXECUTION PIPELINES', None),
        (320, r'^10\.15 FPU INSTRUCTION EXECUTION TIMES', None),
    ]),
    (['E2'], 'Odd exception vector: the address error vector is fetched '
     'from the wrong place', [
        (239, r'^8\.2\.2 Address Error Exception', None),
    ]),
    (['H4'], 'Alternate master asserting BB without TS: the MC68060 may '
     'take the bus', [
        (207, r'^7\.11 BUS ARBITRATION', None),
    ]),
    (['H5'], 'RSTI must be asserted for 11 BCLK periods, not 10', [
        (226, r'minimum of ten BCLK',
         'Not corrected in this edition: it still says ten BCLK cycles at '
         'power-on.'),
        (228, r'at least ten',
         'Not corrected in this edition: it still says ten BCLK periods, '
         'and Figure 7-49 still marks "t > 10".'),
    ]),
    (['H6'], 'EDEBUG and implicit bus ownership: data bus driven one clock '
     'too long', [
        (69, r'^EDEBUG—Enable Debug Features', None),
        (324, r'EDEBUG bit to enable', None),
    ]),
    (['J2'], 'HIGHZ (and debug command $0D) does not three-state the outputs', [
        (267, r'^9\.1\.2\.7 HIGHZ', None),
        (290, r'^\$0D', None),
    ]),
    (['J3'], 'EXTEST: the data-bus output cells capture undefined data', [
        (265, r'^9\.1\.2\.1 EXTEST', None),
        (274, r'^142$',
         'The bit list the errata sheet gives - 142, 144, 147 ... 210, 212 - '
         'is exactly the 32 O.Pin cells of D31–D0 in this table. The BSDL '
         'listing of 9.1.6 numbers the same register from the other end '
         '(bit n here is its bit 213 − n), so there these cells are bits 71, '
         '69, 66 ... 3, 1 - the BC_2 output3 cells of D(31) to D(0).'),
    ]),
    (['J4'], 'Boundary scan in LPSTOP with CLK stopped: the CLK cell reads 0', [
        (266, r'^9\.1\.2\.2 LPSAMPLE', None),
        (272, r'^73$', 'Bit 73 is the I.Obs cell of CLK in this table; in '
         'the BSDL listing of 9.1.6, which numbers the register from the '
         'other end, it is bit 140.'),
    ]),
    (['P4'], 'Spec 45a, address hold: at least 2.5 ns', [
        (347, r'^45a$',
         'Not corrected in this edition, which prints 2 ns. Mask sets 1F43G '
         'and 1G65V only. ' + BEFORE_75MHZ),
    ]),
    (['P9'], 'Spec 52, RSTI hold: at least 5 ns', [
        (347, r'^52$',
         'Not corrected in this edition, which prints 2 ns. Mask sets 1F43G '
         'and 1G65V only. ' + BEFORE_75MHZ),
    ]),
    (['P12'], 'Specs 21 and 38 at 50 MHz: 18 ns, not 12', [
        (346, r'^21 BCLK to Data-Out High Impedance',
         'Not corrected in this edition, which prints 12 ns at 50 MHz. Mask '
         'sets 1F43G and 1G65V only.'),
        (346, r'^38 TMx,',
         'Not corrected in this edition, which prints 12 ns at 50 MHz. Mask '
         'sets 1F43G and 1G65V only.'),
    ]),
    (['P13'], 'Spec 42d, IPLx hold: at least 3 ns', [
        (347, r'^42d$',
         'Not corrected in this edition, which prints 2 ns. Mask sets 1F43G '
         'and 1G65V only. ' + BEFORE_75MHZ),
    ]),
    (['G3'], 'LPSTOP operation is sampled, not 100% production tested', [
        (193, r'^7\.8\.2\.1 LPSTOP BROADCAST CYCLE', None),
        (343, r'^LPSTOP Mode, CLK Running', None),
    ]),
    (['G4', 'AD1'], 'The 208-pin CQFP is withdrawn', [
        (355, r'^13\.1 ORDERING INFORMATION',
         'This edition\'s ordering table already lists the PGA package only. '
         'The 240-pin CQFP that the errata sheet names as the replacement, '
         'for the MC68LC060 and MC68EC060 only, is not in this manual; its '
         'pinout was published separately (MC68060PP2) - see '
         'pin-assignments.md.'),
        (357, r'^13\.2\.2 MC68060, MC68LC060, and MC68EC060',
         'This page already carries a diagonal "QFP PACKAGE NOT AVAILABLE - '
         'UPDATED 3/25/98" over the drawing, the date of the addendum.'),
        (359, r'^Figure 13-2\.', None),
    ]),
    (['S1a', 'S1b'], 'One physical page mapped both copyback and writethrough', [
        (106, r'^5\.4 CACHING MODES', None),
    ]),
    (['S2'], 'Cache-mode mismatch in the instruction cache invalidates the '
     'wrong line', [
        (107, r'^5\.4\.2 Cache-Inhibited Accesses',
         'This section promises that a resident line whose page becomes '
         'cache inhibited is invalidated; for the instruction cache, S2 '
         'withdraws that.'),
    ]),
    (['S3'], 'THERM resistor: about 2.8 Ω/°C and 780 Ω at 25 °C', [
        (63, r'^2\.12 THERMAL SENSING PINS',
         'Not corrected in this edition, which still gives 1.2 Ω/°C and '
         '400 Ω. The errata sheet cites page 2-16 of the "rev. 1" manual; '
         'here the paragraph is on page 2-17.'),
    ]),
    (['S4'], 'Spec 55, CLKEN setup: 8 ns at 50 MHz, 7 ns at 66 MHz', [
        (345, r'^CLKEN Input Setup',
         'Already corrected in this edition: 8, 7 and 5.5 ns.'),
    ]),
    (['S5'], 'Output hold specs 12, 19, 58, 60, 62: 2.5 ns, not 3', [
        (346, r'^12 BCLK',
         'Superseded: this edition prints 2 ns (1.5 ns at 75 MHz) for all '
         'five, below the 2.5 ns of the errata sheet, and the lower printed '
         'value is kept in the CSV.'),
    ]),
    (['S6'], 'Specs 15, 41d, 44a, 51 at 66 MHz: 2 ns, not 1', [
        (347, r'^44a$',
         'This edition prints 2 ns at 66 MHz for specs 15, 41d and 51 but '
         'still 1 ns for 44a, the address setup.'),
    ]),
    (['S7'], 'CPUSHP/CINVP on the instruction cache misses set 0 unless '
     'A10–A4 are zero', [
        (105, r'^5\.3 CACHE MANAGEMENT', None),
        (401, r'^2\. CPUSHP pushes', None),
    ]),
    (['S8'], 'SNOOP asserted during reset can corrupt the initial PC fetch', [
        (56, r'^2\.6 SNOOP CONTROL', None),
        (226, r'^7\.13 RESET OPERATION', None),
    ]),
    (['S9'], 'TEA on a discarded cache-inhibited prefetch may be taken', [
        (237, r'^8\.2\.1 Access Error Exception', None),
    ]),
    (['S10'], 'Store/push buffer TEA may be delayed to the next exception', [
        (259, r'^8\.4\.6 Bus Errors and Pending Memory Writes', None),
    ]),
    (['S11'], 'Specs 41d and 51 on leaving LPSTOP: 3 ns', [
        (347, r'^41d$',
         'Applies only to the exit from LPSTOP; otherwise 2 ns, as printed. '
         'The errata sheet gives the 3 ns for 50 MHz and 66 MHz.'),
        (347, r'^51$',
         'Applies only to the exit from LPSTOP; otherwise 2 ns, as printed. '
         'The errata sheet gives the 3 ns for 50 MHz and 66 MHz.'),
        (200, r'^Figure 7-36\.', None),
    ]),
    (['S12'], 'Spec 18 at 66 MHz: 11.5 ns, not 10.4', [
        (346, r'^18 BCLK to Data Out Valid',
         'Not corrected in this edition, which prints 10.4 ns in both 66 MHz '
         'columns.'),
    ]),
    (['S13'], 'Spec 17: 11 ns at 50 MHz, 9 ns at 66 MHz', [
        (347, r'^17$', 'Already corrected in this edition: 11, 9 and 8 ns.'),
    ]),
    (['S14'], 'LPSTOP with CLK stopped: up to 175 mW, not 30 mW', [
        (343, r'^LPSTOP Mode, CLK Stopped Low',
         'Not corrected in this edition, which prints 30 mW in every column '
         'that has a value.'),
    ]),
]


# -------------------------------------------------------------- the parts ----
def part_of(pdf_page):
    for slug, first, last, root in PARTS:
        if first <= pdf_page <= last:
            return slug, pdf_page - first + 1, root
    raise ValueError(pdf_page)


def lines_with_boxes(path, page):
    """(text, x0, y0, y1) for each line, in PDF points from the top left."""
    xml = subprocess.run(['pdftotext', '-bbox-layout', '-f', str(page), '-l',
                          str(page), path, '-'], capture_output=True, text=True,
                         check=True).stdout
    out = []
    for m in re.finditer(r'<line xMin="([\d.]+)" yMin="([\d.]+)" xMax="[\d.]+" '
                         r'yMax="([\d.]+)">(.*?)</line>', xml, re.S):
        words = re.findall(r'<word [^>]*>(.*?)</word>', m.group(4))
        text = ' '.join(words).replace('&lt;', '<').replace('&gt;', '>') \
                              .replace('&quot;', '"').replace('&amp;', '&')
        out.append((text, float(m.group(1)), float(m.group(2)), float(m.group(3))))
    return out


def folio(path, page):
    text = subprocess.run(['pdftotext', '-layout', '-f', str(page), '-l',
                           str(page), path, '-'], capture_output=True, text=True,
                          check=True).stdout
    # Section 12 decodes its apostrophe as "Õ".
    m = re.search(r'^\s*(\S+-\d+)\s+M68060 USER.S MANUAL|M68060 USER.S MANUAL\s+(\S+-\d+)\s*$',
                  text, re.M)
    return m.group(1) or m.group(2)


def pdf_string(token):
    """The bytes of a PDF string token, <hex> or (literal)."""
    if token.startswith(b'<'):
        return bytes.fromhex(token[1:-1].decode())
    out, body, i = bytearray(), token[1:-1], 0
    escapes = {ord('n'): 10, ord('r'): 13, ord('t'): 9, ord('b'): 8, ord('f'): 12}
    while i < len(body):
        c = body[i]
        if c != 0x5c:
            out.append(c)
            i += 1
            continue
        nxt = body[i + 1]
        if 0x30 <= nxt <= 0x37:
            digits = re.match(rb'[0-7]{1,3}', body[i + 1:i + 4]).group()
            out.append(int(digits, 8) & 0xff)
            i += 1 + len(digits)
        else:
            out.append(escapes.get(nxt, nxt))
            i += 2
    return bytes(out)


def annotate(path, notes):
    """Replace this script's annotations in one part with NOTES."""
    js = r'''
var doc = new PDFDocument(%s);
var notes = %s;
var removed = 0;
for (var p = 0; p < doc.countPages(); p++) {
  var page = doc.loadPage(p);
  var list = page.getAnnotations();
  for (var i = 0; i < list.length; i++)
    if (list[i].getAuthor() == %s) { page.deleteAnnotation(list[i]); removed++; }
}
for (var i = 0; i < notes.length; i++) {
  var n = notes[i];
  var page = doc.loadPage(n.page - 1);
  var a = page.createAnnotation("Text");
  a.setRect(n.rect);
  a.setContents(n.text);
  a.setAuthor(%s);
  a.setIcon("Comment");
  a.setColor([1, 0.85, 0]);
  a.update();
}
if (removed || notes.length) doc.save(%s, "garbage=compact");
print(removed);
''' % (json.dumps(path), json.dumps(notes), json.dumps(AUTHOR),
       json.dumps(AUTHOR), json.dumps(path + '.tmp'))
    with tempfile.NamedTemporaryFile('w', suffix='.js', delete=False) as fh:
        fh.write(js)
        script = fh.name
    try:
        out = subprocess.run(['mutool', 'run', script], capture_output=True,
                             text=True, check=True).stdout
    finally:
        os.unlink(script)
    if os.path.exists(path + '.tmp'):
        # The second half of the file identifier is made afresh on each save.
        # Setting it to the first, which is the file's permanent identifier,
        # makes a rerun reproduce the part byte for byte. Same length, so the
        # cross-reference offsets stand.
        # mutool writes the first half as hex or, when its bytes happen to be
        # mostly printable, as a literal string; the second is always hex.
        with open(path + '.tmp', 'rb') as fh:
            data = fh.read()
        ids = list(re.finditer(rb'/ID\s*\[\s*(<[0-9A-Fa-f]+>|\((?:\\.|[^\\)])*\))'
                               rb'\s*<([0-9A-Fa-f]+)>', data, re.S))
        assert len(ids) == 1, path
        first = pdf_string(ids[0].group(1)).hex().upper().encode()
        assert len(first) == len(ids[0].group(2)), path
        data = data[:ids[0].start(2)] + first + data[ids[0].end(2):]
        with open(path, 'wb') as fh:
            fh.write(data)
        os.unlink(path + '.tmp')
    return int(out.split()[-1])


# ------------------------------------------------------------ the README ----
def md_quote(text):
    return text.replace('*', r'\*').replace('_', r'\_')


def scope(key, masks):
    """Which mask sets an item concerns, in words."""
    if key == 'AD1':
        return 'MC68060, MC68LC060 and MC68EC060'
    if key.startswith('S'):
        return 'every mask set (specification change)'
    sets = masks[key]
    return 'mask set%s %s' % ('s' if len(sets) > 1 else '',
                              ' and '.join('%s (%s)' % (m, ', '.join(p))
                                           for m, p in sets))


def source_name(key):
    return ADDENDUM_NAME if key == 'AD1' else ERRATA_NAME


def label(key):
    return 'Addendum' if key == 'AD1' else key


def anchor(key):
    return 'erratum-' + key.lower()


def main():
    for path in (ERRATA, ADDENDUM):
        if not os.path.exists(path):
            sys.exit('%s not found - see the root README for how to identify it'
                     % path)
        with open(path, 'rb') as fh:
            digest = hashlib.sha256(fh.read()).hexdigest()
        if digest != SHA256[path]:
            sys.exit('%s is not the edition this was written for (sha256 %s)'
                     % (path, digest))
    texts = dict(read_errata())
    texts.update(read_addendum())
    masks, _ = read_masks()
    assert set(masks) == {k for k in texts if k[0] in 'IFEHJPG'}, \
        set(masks) ^ {k for k in texts if k[0] in 'IFEHJPG'}
    used = [k for keys, _, _ in ITEMS for k in keys]
    assert sorted(used) == sorted(texts), set(texts) ^ set(used)

    # Resolve each target to a part, a page in it and a place on that page.
    per_part, per_section = {}, {}
    for keys, title, targets in ITEMS:
        for pdf_page, pattern, remark in targets:
            slug, page, root = part_of(pdf_page)
            path = os.path.join(HERE, slug + '.pdf')
            # "<N:" in front of a pattern keeps it to the left of x = N, for
            # a word that a table also prints in a column further right.
            limit = re.match(r'<(\d+):', pattern)
            if limit:
                pattern = pattern[limit.end():]
            hits = [l for l in lines_with_boxes(path, page)
                    if re.search(pattern, l[0])
                    and (not limit or l[1] < int(limit.group(1)))]
            assert len(hits) == 1, (pdf_page, pattern, hits)
            _, x0, y0, y1 = hits[0]
            printed = folio(path, page)
            per_part.setdefault(slug, []).append([page, x0, y0, y1, keys, title,
                                                  remark, printed])
            per_section.setdefault(slug, []).append(
                (pdf_page, printed, keys, title, remark))

    total = 0
    for slug, first, last, root in PARTS:
        path = os.path.join(HERE, slug + '.pdf')
        notes, taken = [], {}
        for page, x0, y0, y1, keys, title, remark, printed in per_part.get(slug, []):
            # Notes for one line sit side by side in the margin.
            k = (page, round(y0))
            n = taken.get(k, 0)
            taken[k] = n + 1
            left = max(4.0, x0 - 24 - 22 * n)
            body = [title, '']
            for key in keys:
                body += ['%s, %s - %s:' % (source_name(key),
                                           'item' if key == 'AD1' else key,
                                           scope(key, masks)),
                         texts[key][1], '']
            if remark:
                body += ['Note: ' + remark]
            notes.append({'page': page, 'rect': [left, y0 - 2, left + 18, y0 + 16],
                          'text': '\n'.join(body).strip()})
        removed = annotate(path, notes)
        total += len(notes)
        if notes or removed:
            print('%-58s %2d notes (%d replaced)' % (slug + '.pdf', len(notes),
                                                     removed))
    print('%d notes from %d errata items and %d addendum item'
          % (total, sum(1 for k in texts if k != 'AD1'), 1))

    # The README listing: by section, then every item once, verbatim.
    out = [BEGIN, '', '### By section of the manual', '']
    for slug, first, last, root in PARTS:
        entries = sorted(per_section.get(slug, []), key=lambda e: e[0])
        if not entries:
            continue
        out += ['#### [%s](%s.pdf)' % (root, slug), '']
        grouped = {}
        for pdf_page, printed, keys, title, remark in entries:
            grouped.setdefault(title, (keys, []))[1].append((printed, remark))
        for title, (keys, pages) in grouped.items():
            names = ', '.join('[%s](#%s)' % (label(k), anchor(k)) for k in keys)
            out.append('* **%s %s — %s.** %s.' % (
                'pp.' if len(pages) > 1 else 'p.',
                ', '.join(p for p, _ in pages), title, names))
            for printed, remark in pages:
                if remark:
                    out += ['', '  ' + ('*p. %s:* ' % printed if len(pages) > 1
                                        else '') + md_quote(remark)]
            out.append('')
    out += ['### The items, verbatim', '']
    heading = None
    for key in list(read_errata()) + ['AD1']:
        h = texts[key][0]
        if h != heading:
            out += ['#### %s' % (h if key != 'AD1' else ADDENDUM_NAME), '']
            heading = h
        out += ['<a id="%s"></a>**%s** — %s.' % (anchor(key), label(key),
                                                 scope(key, masks)), '']
        if key == 'AD1':
            out += ['> ' + md_quote(texts[key][1]), '']
        else:
            out += ['```text', texts[key][1], '```', '']
    out.append(END)
    with open(README, encoding='utf-8') as fh:
        readme = fh.read()
    start, stop = readme.index(BEGIN), readme.index(END) + len(END)
    readme = readme[:start] + '\n'.join(out) + readme[stop:]
    with open(README, 'w', encoding='utf-8') as fh:
        fh.write(readme)
    print('README.md: %d entries in %d sections'
          % (sum(len(v) for v in per_section.values()), len(per_section)))


if __name__ == '__main__':
    sys.exit(main())
