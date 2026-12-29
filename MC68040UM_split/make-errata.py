#!/usr/bin/env python3
"""Attach Motorola's published errata to the part PDFs, and list them in README.md.

Two documents correct or clarify this manual after the fact:

  * the "Addendum to MC68040 User Manual" (order number MC68040UMAD/AD, dated
    June 22, 1998), a five-page PDF of five titled corrections followed by
    nineteen numbered "General Operation" clarifications and one unnumbered
    paragraph between items 3 and 4;
  * "Documentation Clarification for MC68040: 2E42K mask set, MC68EC040 &
    MC68LC040: 2E71M mask set", an undated plain-text file of twelve numbered
    items, eleven of which restate addendum items in other words.

Neither is in this repository, for the same reason the manual is not. Their
text is read from them at run time and carried into the parts verbatim: each
item becomes a sticky-note annotation on every page it concerns, placed at
the left margin beside the heading, caption or line it is about, and its
entry in README.md is regenerated between two marker comments.

Which page an item concerns is not mechanical - the addendum gives a page for
its titled corrections only - so it is carried below as data, one anchor per
target: a PDF page of the whole manual and a pattern that must match exactly
one line on that page. Where the manual already says what an item says, or
the two documents disagree, the remark carried with the target says so.

Annotations written by this script carry the author AUTHOR. Any already
present with that author are removed first, so running it twice changes
nothing, and running split-mc68040um.py (which rebuilds the parts) and then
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
ADDENDUM = os.path.join(ROOT, 'MC68040-User-Manual-Errata.pdf')
CLARIFICATION = os.path.join(ROOT, 'MC68040DE_D.txt')
README = os.path.join(HERE, 'README.md')

SHA256 = {
    ADDENDUM: '9e1964382f1593a98fb468e71a345f8b2256d7510c85036385a77392e5099a29',
    CLARIFICATION: '9d2a87ba2c2259253caedff639de63830c51ad9410340868b3060fd5bf9fd987',
}

AUTHOR = 'Published errata (make-errata.py)'
BEGIN = '<!-- make-errata.py: begin -->'
END = '<!-- make-errata.py: end -->'

ADDENDUM_NAME = 'Addendum to MC68040 User Manual (MC68040UMAD/AD, June 22, 1998)'
CLARIFICATION_NAME = ('Documentation Clarification for MC68040 (2E42K mask set), '
                      'MC68EC040 & MC68LC040 (2E71M mask set)')

_spec = importlib.util.spec_from_file_location(
    'split', os.path.join(HERE, 'split-mc68040um.py'))
split = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(split)
PARTS = split.PARTS


# ---------------------------------------------------------- the addendum ----
# Extracted without -layout, the text arrives one paragraph line at a time,
# in MacRoman's punctuation read as Latin-1.
MACROMAN = str.maketrans({'Õ': '’', 'Ô': '‘', 'Ó': '”', 'Ò': '“'})
TITLED = ['Theta Jc for FE (Ceramic Quad) package:',
          'PGA Drawing correction:',
          'Erroneous Bus Arbitration Examples:',
          'State Machine Transition:',
          'Access Error Stack Frame Combonations:']
# Page furniture: the disclaimer at the foot of page 1, the running heads and
# folios, and the boilerplate of the last page.
FURNITURE = re.compile(
    r'Motorola reserves the right to make changes without'
    r'|MC68040 USER.S MANUAL ADDENDUM|^MOTOROLA$|^\d$'
    r'|SEMICONDUCTOR PRODUCT INFORMATION'
    r'|This document contains information on a product'
    r'|Revision 0\.1|Motorola, Inc\. All Rights')


def read_addendum():
    text = subprocess.run(['pdftotext', ADDENDUM, '-'], capture_output=True,
                          text=True, check=True).stdout.translate(MACROMAN)
    text = text[text.index('Theta Jc'):text.index('Motorola makes no warranty')]
    items, cur = {}, None
    for line in text.split('\n'):
        line = line.strip()
        if not line or FURNITURE.search(line):
            continue
        title = [t for t in TITLED if line.startswith(t)]
        num = re.match(r'^(\d{1,2})\.\s*([A-Z].*)$', line)
        if title:
            cur = 'A%d' % (TITLED.index(title[0]) + 1)
            items[cur] = [title[0].rstrip(':'), line[len(title[0]):].strip()]
        elif line.startswith(('General Operation:', 'The following items')):
            cur = None
        elif num:
            cur = 'G%s' % num.group(1)
            items[cur] = ['General Operation item %s' % num.group(1), num.group(2)]
        elif line.startswith('If in supervisor mode'):
            # Unnumbered, printed between items 3 and 4.
            cur = 'G3a'
            items[cur] = ['General Operation, unnumbered paragraph after item 3',
                          line]
        elif cur is not None:
            # None: the preamble of the General Operation list.
            items[cur][1] += ' ' + line
    want = ['A%d' % i for i in range(1, 6)] + ['G%d' % i for i in range(1, 20)]
    assert sorted(items) == sorted(want + ['G3a']), sorted(items)
    return {k: (t, re.sub(r'\s+', ' ', v).strip()) for k, (t, v) in items.items()}


# ----------------------------------------------------- the clarification ----
def read_clarification():
    with open(CLARIFICATION, encoding='latin-1') as fh:
        text = fh.read()
    body = text[:text.index('DOCUMENTATION CLARIFICATION CHANGE HISTORY')]
    items = {}
    for m in re.finditer(r'^(\d{1,2})\.\)\s+(.*?)(?=^\d{1,2}\.\)|\Z)', body,
                         re.M | re.S):
        items['D%s' % m.group(1)] = ('Item %s.)' % m.group(1),
                                     re.sub(r'\s+', ' ', m.group(2)).strip())
    assert sorted(items) == sorted('D%d' % i for i in range(1, 13)), items
    return items


# ----------------------------------------------------------- the targets ----
# (item keys, short title of this repository's, targets). Each target is
# (PDF page of the whole manual, pattern matching one line there, remark or
# None). Keys pair an addendum item with the clarification item saying the
# same thing.
ITEMS = [
    (['A1'], 'θJC of the 184-pin QFP (FE) package', [
        (329, r'^11\.2 THERMAL CHARACTERISTICS',
         'This table gives θJC for the PGA package only. The FE suffix is the '
         '184-pin QFP of §12.1, ordered only as MC68LC040, MC68EC040 and '
         'MC68040V, so the value matters to Appendices A, B and C rather than '
         'to this section.'),
        (367, r'^A\.6\.2 Thermal Characteristics',
         'The MC68LC040 is sold in the FE package (§12.1), but this table gives '
         'θJC for the PGA package only. The addendum supplies the missing '
         'value: 3 °C/W, the same.'),
        (387, r'^B\.7\.2 Thermal Characteristics',
         'The MC68EC040 is sold in the FE package (§12.1), but this table gives '
         'θJC for the PGA package only. The addendum supplies the missing '
         'value: 3 °C/W, the same.'),
        (415, r'^C\.7\.2 Thermal Characteristics',
         'Resolves this table\'s "TBD" for the surface-mount package: 3 °C/W, '
         'as for the PGA.'),
    ]),
    (['A2'], 'Pin S6 is MDIS, not Internal Logic GND', [
        (352, r'^Internal Logic',
         'Confirmed on this page: the drawing shows MDIS at S6, and the table '
         'lists S6 under Internal Logic GND.'),
        (353, r'^Internal Logic',
         'Confirmed on this page: the drawing shows MDIS at S6, and the table '
         'lists S6 under Internal Logic GND.'),
        (354, r'^Internal Logic',
         'The addendum names pages 12-2, 12-3 and 12-5, but the third page '
         'with the fault is this one, 12-4 (MC68EC040): its table lists S6 '
         'under Internal Logic GND while its drawing shows JS1 there, not '
         'MDIS - the MC68EC040 has no MMU to disable.'),
        (355, r'^Internal Logic',
         'Named by the addendum, but this page is already correct: its table '
         'omits S6, and its drawing labels S6 MDIS* ("On MC68EC040V this pin '
         'is called JS1"). The page with the fault is 12-4.'),
    ]),
    (['A3'], 'The bus arbitration examples contain errors', [
        (194, r'^7\.8\.2 Bus Arbitration Examples',
         'The addendum calls this "Section 8.2"; pages 7-52 to 7-58 hold '
         '§7.8.2 Bus Arbitration Examples, and §8.2 is Exception Types.'),
    ]),
    (['A4'], 'Figure 7-30: Implicit Ownership to OWN/PARK needs BG and IBR', [
        (189, r'^Figure 7-30\.', None),
    ]),
    (['A5'], 'Table 8-6: "Write PD3-0 and skip" applies to one case only', [
        (244, r'^Table 8-6\.',
         'Quoted as printed, including "the the" and "(2M16=1)in".'),
    ]),
    (['G1'], 'TLN1–TLN0 are not valid during instruction line fetches', [
        (108, r'^5\.3\.3 Transfer Line Number',
         'Already stated: this paragraph makes the TLNx signals undefined '
         'for other accesses to instruction space, and its continuation on '
         'the next page (5-7) says the TLNx pins do not indicate the correct '
         'TLN number when an instruction cache burst fill occurs.'),
    ]),
    (['G2'], 'RESET signals exception stacking on PST3–PST0', [
        (114, r'^5\.9\.1 Processor Status', None),
    ]),
    (['G3'], 'BR may be asserted and negated with no bus cycle', [
        (112, r'^5\.6\.1 Bus Request',
         'Already stated here, as the "disregard request condition".'),
        (186, r'^7\.8 BUS ARBITRATION', None),
    ]),
    (['G3a'], 'Address error on RTE: the stacked SR has the S bit set', [
        (221, r'^8\.2\.2 Address Error Exception', None),
        (233, r'odd address PC and an',
         'Already stated here, in §8.4; where the addendum says "for the '
         '030", this page says "for previous members of the M68000 family".'),
    ]),
    (['G4', 'D2'], 'One BCLK edge with every BG negated between bus tenures', [
        (112, r'^5\.6\.2 Bus Grant', None),
        (186, r'^7\.8 BUS ARBITRATION', None),
        (190, r'designed so that all bus grants',
         'Already required here, in §7.8.1, with "nagated" for "negated".'),
    ]),
    (['G5', 'D1'], 'A locked access can hit in a disabled data cache', [
        (49, r'^2\.2\.2\.5 CACHE CONTROL REGISTER', None),
        (91, r'^If the data cache is re-enabled',
         'Already stated here; the clarifications add the remedy, '
         'invalidating the data cache when it is disabled.'),
    ]),
    (['G6', 'D4'], 'MOVE16 write-protect fault with Ax = Ay loses a dirty line', [
        (91, r'^Accesses by the MOVE16 instruction', None),
    ]),
    (['D5'], 'MOVE16 (Ax)+,(Ay)+ with Ax = Ay increments once', [
        (41, r'^7\. MOVE16 \(ax\)\+',
         'Already Table 1-4\'s note 7, nearly word for word. The addendum has '
         'no item of its own for it, but its item 6 depends on it.'),
    ]),
    (['G7', 'D3'], 'LOCK is asserted during the line push of a locked access', [
        (109, r'^5\.3\.7 Lock', None),
        (168, r'^7\.4\.5 Read-Modify-Write Transfers',
         'Already stated here: "LOCK may assert during the line push bus '
         'cycle".'),
    ]),
    (['G8', 'D6'], 'TEA on a line push near an interrupt: spurious interrupt', [
        (219, r'^8\.2\.1 Access Fault Exception',
         'The addendum calls the exception that should be taken "Access Error", '
         'the clarification "Access Fault"; the manual\'s name is Access '
         'Fault, its stack frame the access error stack frame.'),
        (225, r'^8\.2\.9 Interrupt Exception', None),
    ]),
    (['G9', 'D9'], 'Misaligned reads of shared memory and snoop invalidation', [
        (93, r'^4\.5 CACHE COHERENCY', None),
        (201, r'^7\.9 BUS SNOOPING OPERATION', None),
    ]),
    (['G10', 'D7'], 'TEA on the second line of a misaligned copyback write', [
        (219, r'^8\.2\.1 Access Fault Exception', None),
    ]),
    (['G11', 'D8'], 'TA asserted with TS during burst-inhibited transfers', [
        (111, r'^5\.4\.6 Transfer Burst Inhibit', None),
    ]),
    (['G12'], 'MOVES then MOVEM: CM bit wrongly set, interrupts held off', [
        (238, r'^CM—Continuation of MOVEM', None),
    ]),
    (['G13'], 'No descriptors in copyback pages, no U=0 M=1 descriptors', [
        (61, r'^Table and page descriptors must not',
         'This paragraph already forbids U=0, M=1 with PDT 01 or 11, and '
         'warns about copyback tables for a MOVE16 table search; the '
         'addendum widens both to every table and page descriptor.'),
    ]),
    (['G14'], 'The TCR P bit is undefined after reset', [
        (53, r'^3\.1\.2 Translation Control Register', None),
    ]),
    (['G15', 'D10'], 'An exception-causing opcode at the end of a missing page', [
        (222, r'^8\.2\.4 Illegal Instruction', None),
    ]),
    (['G16'], 'I/O peripherals sensitive to double writes', [
        (240, r'^8\.4\.6\.7 ACCESS ERROR STACK FRAME',
         'Quoted as printed, including "Do not the use of" and the list '
         'naming movem twice.'),
    ]),
    (['G17', 'D11'], 'Tablewalk during stacking: WB1 duplicated in WB2', [
        (239, r'^8\.4\.6\.3 WRITE-BACK STATUS',
         'The two documents disagree: the clarification says WB1 and WB3, '
         'the addendum WB1 and WB2. The addendum\'s pseudo-code compares WB1 '
         'with WB2, so WB2 is meant.'),
    ]),
    (['G18', 'D12'], 'MOVE16 write ATC fault invalidates a dirty line', [
        (62, r'^3\.2\.2\.2 PAGE DESCRIPTORS', None),
    ]),
    (['G19'], 'BSUN handlers must use the stacked PC, not the FPIAR', [
        (250, r'^9\.2\.4 Floating-Point Instruction Address Register', None),
        (269, r'^9\.7\.1 Branch/Set On Unordered',
         'Consistent with the next page (9-26), which says the M68040FPSP '
         'copies the stacked PC into the FPIAR before calling the user BSUN '
         'handler, for MC68881/MC68882 compatibility.'),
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
        text = ' '.join(words).replace('&amp;', '&').replace('&lt;', '<') \
                              .replace('&gt;', '>').replace('&quot;', '"')
        out.append((text, float(m.group(1)), float(m.group(2)), float(m.group(3))))
    return out


def folio(path, page):
    text = subprocess.run(['pdftotext', '-layout', '-f', str(page), '-l',
                           str(page), path, '-'], capture_output=True, text=True,
                          check=True).stdout
    m = re.search(r'^\s*(\S+-\d+)\s+M68040 USER.S MANUAL|M68040 USER.S MANUAL\s+(\S+-\d+)\s*$',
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


def item_label(key):
    """(source, item) - the item as each document numbers it."""
    if key.startswith('A'):
        return 'Addendum', '“%s”' % TITLED[int(key[1]) - 1].rstrip(':')
    if key == 'G3a':
        return 'Addendum', 'General Operation, unnumbered paragraph after item 3'
    if key.startswith('G'):
        return 'Addendum', 'General Operation item %s' % key[1:]
    return 'Clarification', 'item %s' % key[1:]


def main():
    for path in (ADDENDUM, CLARIFICATION):
        if not os.path.exists(path):
            sys.exit('%s not found - see the root README for how to identify it'
                     % path)
        with open(path, 'rb') as fh:
            digest = hashlib.sha256(fh.read()).hexdigest()
        if digest != SHA256[path]:
            sys.exit('%s is not the edition this was written for (sha256 %s)'
                     % (path, digest))
    texts = dict(read_addendum())
    texts.update(read_clarification())
    used = [k for keys, _, _ in ITEMS for k in keys]
    assert sorted(used) == sorted(texts), set(texts) ^ set(used)

    # Resolve each target to a part, a page in it and a place on that page.
    per_part, per_section = {}, {}
    for keys, title, targets in ITEMS:
        for pdf_page, pattern, remark in targets:
            slug, page, root = part_of(pdf_page)
            path = os.path.join(HERE, slug + '.pdf')
            hits = [l for l in lines_with_boxes(path, page)
                    if re.search(pattern, l[0])]
            assert len(hits) == 1, (pdf_page, pattern, hits)
            _, x0, y0, y1 = hits[0]
            printed = folio(path, page)
            per_part.setdefault(slug, []).append([page, x0, y0, y1, keys, title,
                                                  remark, printed, hits[0][0]])
            per_section.setdefault(slug, []).append(
                (pdf_page, printed, hits[0][0], keys, title, remark))

    total = 0
    for slug, first, last, root in PARTS:
        path = os.path.join(HERE, slug + '.pdf')
        notes, taken = [], {}
        for page, x0, y0, y1, keys, title, remark, printed, line in per_part.get(slug, []):
            # Notes for one line sit side by side in the margin.
            k = (page, round(y0))
            n = taken.get(k, 0)
            taken[k] = n + 1
            left = max(4.0, x0 - 24 - 22 * n)
            body = [title, '']
            for key in keys:
                source, item = item_label(key)
                name = ADDENDUM_NAME if source == 'Addendum' else CLARIFICATION_NAME
                body += ['%s, %s:' % (name, item), texts[key][1], '']
            if remark:
                body += ['Note: ' + remark]
            notes.append({'page': page, 'rect': [left, y0 - 2, left + 18, y0 + 16],
                          'text': '\n'.join(body).strip()})
        removed = annotate(path, notes)
        total += len(notes)
        if notes or removed:
            print('%-58s %2d notes (%d replaced)' % (slug + '.pdf', len(notes),
                                                     removed))
    print('%d notes from %d addendum and %d clarification items'
          % (total, sum(1 for k in texts if k[0] in 'AG'),
             sum(1 for k in texts if k[0] == 'D')))

    # The README listing, one subsection per part that has entries.
    out = [BEGIN, '']
    for slug, first, last, root in PARTS:
        entries = sorted(per_section.get(slug, []), key=lambda e: e[0])
        if not entries:
            continue
        out += ['### [%s](%s.pdf)' % (root.replace(' - ', ' — '), slug), '']
        # An item concerning several pages of one part is listed once.
        grouped = {}
        for pdf_page, printed, line, keys, title, remark in entries:
            grouped.setdefault(title, (keys, []))[1].append((printed, remark))
        for title, (keys, pages) in grouped.items():
            names = []
            for k in keys:
                source, item = item_label(k)
                names.append('%s %s' % (source, item) if source == 'Clarification'
                             else '%s, %s' % (source, item))
            out.append('* **%s %s — %s.** %s.' % (
                'pp.' if len(pages) > 1 else 'p.',
                ', '.join(p for p, _ in pages), title, ' = '.join(names)))
            for k in keys:
                out += ['', '  > %s' % md_quote(texts[k][1])]
            for printed, remark in pages:
                if remark:
                    out += ['', '  ' + ('*p. %s:* ' % printed if len(pages) > 1
                                        else '') + md_quote(remark)]
            out.append('')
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
