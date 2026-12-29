#!/usr/bin/env python3
"""Split MC68060UM.pdf into one PDF per section, keeping and extending its outline.

Like the MC68020 and MC68040 manuals, this one has a real text layer and
arrives with an outline of its own - 303 bookmarks, down to the third
heading level. The file carries an owner password (printing and copying
allowed), which pdftk warns about and ignores. Two things are done with it:

  * the outline is carried into the parts and remapped to the new page
    numbering, with each entry verified against the page it claims by
    finding its paragraph number at the head of a line there;
  * the figure and table captions are added, so each part can be navigated
    to a particular diagram. The titles come from the front-matter lists and
    the pages from the body, for the reasons given in README.md.

When the errata documents are present, make-errata.py is run afterwards to
attach them to the rebuilt parts.
"""
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), 'MC68060UM.pdf')

TITLE = "M68060 User's Manual"

# ---------------------------------------------------------------- parts -----
# (slug, first PDF page, last PDF page, bookmark root title). The boundaries
# are the manual's own top-level bookmarks, and the roots keep their
# spellings, but for two: the outline has no entry for Appendix A (or for
# pages 1-3, the front matter), and spells Appendix D "Insturctions".
PARTS = [
    ('00-front-matter',                          1,   3, 'Front Matter'),
    ('01-preface',                               4,   4, 'Preface'),
    ('02-acronym-list',                          5,   6, 'Acronym List'),
    ('03-table-of-contents',                     7,  16, 'Table of Contents'),
    ('04-list-of-illustrations',                17,  20, 'List of Illustrations'),
    ('05-list-of-tables',                       21,  24, 'List of Tables'),
    ('06-section-01-introduction',              25,  46, 'Sec. 1- Introduction'),
    ('07-section-02-signal-description',        47,  64,
     'Sec. 2 - Signal Description'),
    ('08-section-03-integer-unit',              65,  69, 'Sec. 3- Integer Unit'),
    ('09-section-04-memory-management-unit',    70,  99,
     'Sec. 4- Memory Management Unit'),
    ('10-section-05-caches',                   100, 118, 'Sec. 5- Caches'),
    ('11-section-06-floating-point-unit',      119, 155,
     'Sec. 6- Floating-Point Unit'),
    ('12-section-07-bus-operation',            156, 232, 'Sec. 7- Bus Operation'),
    ('13-section-08-exception-processing',     233, 261,
     'Sec. 8- Exception Processing'),
    ('14-section-09-jtag-and-debug-pipe-control-modes', 262, 296,
     'Sec. 9- IEEE 1149-1 Test and Debug Pipe Control Modes'),
    ('15-section-10-instruction-execution-timing', 297, 322,
     'Sec. 10- Instruction Execution Timing'),
    ('16-section-11-applications-information', 323, 342,
     'Sec. 11- Applications Information'),
    ('17-section-12-electrical-and-thermal-characteristics', 343, 354,
     'Sec. 12 - Electrical and Thermal Characteristics'),
    ('18-section-13-ordering-information-and-mechanical-data', 355, 359,
     'Sec. 13 - Ordering Information and Mechanical Data'),
    ('19-appendix-a-mc68lc060',                360, 360, 'Appx. A- MC68LC060'),
    ('20-appendix-b-mc68ec060',                361, 361, 'Appx. B-MC68EC060'),
    ('21-appendix-c-mc68060-software-package', 362, 390,
     'Appx. C- MC68060 Software Package'),
    ('22-appendix-d-mc68060-instructions',     391, 416,
     'Appx. D- MC68060 Instructions'),
]

# Pages 1-2 are the cover and the title page and carry no footer.
FOLIO_OVERRIDE = {1: '', 2: ''}

# The number's separator is a hyphen. A full stop is accepted too, as in the
# MC68040 manual's "Table 10.1.", and would be reported; this manual has none.
CAPTION = re.compile(r'^(\s+)(Figure|Table)\s+([0-9A-Z]{1,2}[-.][0-9]{1,2})\.\s*(.*?)\s*$')

# Where the front-matter list and the body caption disagree, the body's
# wording is used, because it is what the reader sees at the figure.
#
# Section 12 is a replacement, set later than the rest of the manual (its
# footers decode differently, and it covers the 75 MHz parts and the TBGA
# package), and the list of illustrations was not brought up to date with
# it. The list still gives the old section's figures, 12-12 to 12-20 on
# pages 12-3 to 12-14; the replacement numbers its eight figures 12-1 to
# 12-8 and has no counterpart to the list's 12-13, "Drive Levels and Test
# Points for AC Specifications". The new captions are taken from the body.
TITLE_FROM_BODY = {
    ('Figure', '12-1'): 'Clock Input Timing Diagram',
    ('Figure', '12-2'): 'Reset Configuration Timing',
    ('Figure', '12-3'): 'Read/Write Timing',
    ('Figure', '12-4'): 'Bus Arbitration Timing',
    ('Figure', '12-5'): 'Bus Arbitration Timing (Continued)',
    ('Figure', '12-6'): 'CLA Timing',
    ('Figure', '12-7'): 'Snoop Timing',
    ('Figure', '12-8'): 'Other Signals Timing',
}
STALE_LIST = {('Figure', '12-%d' % n) for n in range(12, 21)}

# Headings the source outline numbers wrongly, kept as printed and verified
# against the number the page carries. Unlike the MC68040's, this outline
# has none.
OUTLINE_MISNUMBERED = {}
LIST_NUM = re.compile(r'^\s*([0-9A-Z]{1,2}-[0-9]{1,2})\s+(\S.*?)\s*$')
LIST_END = re.compile(r'^(.*?)\s*\.{3,}\s*[0-9A-Z]+-[0-9]+\s*$')
LIST_SKIP = ('Figure', 'Table', 'Paragraph', 'Number', 'Title', 'Page',
             'For More', 'Go to', 'Freescale')

# The front-matter lists are set in a font the extraction reads correctly;
# the body pages are not, and render the same characters as whatever the
# MacRoman or Symbol code point happens to be in Latin-1. Comparing a body
# line with a list title means putting the list title back into the body's
# spelling first. Whitespace goes too, since the overbar font sets signal
# names with gaps the list titles do not have.
AS_BODY_SPELLS_IT = str.maketrans({
    '—': 'Ñ', '–': 'Ð', '’': 'Õ', '“': 'Ò', '”': 'Ó',
    'θ': 'q', 'µ': 'm', '≤': '£', '≥': '³', '±': '±', '°': 'û',
})


def fold(text):
    return re.sub(r'\s+', '', text).translate(AS_BODY_SPELLS_IT)
HEADING = re.compile(r'^\s*([0-9]{1,2}(?:\.[0-9]{1,2}){0,3})\s')
FOOTER = re.compile(r"USER.S MANUAL")


def pages_of(path):
    out = subprocess.run(['pdftotext', '-layout', path, '-'],
                         capture_output=True, text=True, check=True).stdout
    chunks = out.split('\f')
    while chunks and not chunks[-1].strip():
        chunks.pop()
    return chunks


def read_folios(pages):
    """The printed folio of every page, off its own running footer.

    The footer is MOTOROLA <manual> <folio> on a recto and <folio> <manual>
    MOTOROLA on a verso, so the folio is whichever end is not MOTOROLA.
    """
    out = {}
    for i, page in enumerate(pages, 1):
        for line in page.split('\n'):
            if FOOTER.search(line):
                parts = line.split()
                if parts and parts[0] == 'MOTOROLA':
                    out[i] = parts[-1]
                elif parts:
                    out[i] = parts[0]
                break
    return out


def read_outline():
    """The manual's own bookmarks, as (title, level, page).

    An entry pointing at page 0 would name no page and is left out, as the
    MC68040 manual's stray "040UM.pdf" is; this outline has none.
    """
    dump = subprocess.run(['pdftk', SRC, 'dump_data_utf8'],
                          capture_output=True, text=True, check=True).stdout
    out, title, level = [], None, None
    for line in dump.split('\n'):
        if line.startswith('BookmarkTitle: '):
            title = line[15:]
        elif line.startswith('BookmarkLevel: '):
            level = int(line[15:])
        elif line.startswith('BookmarkPageNumber: '):
            if int(line[20:]) > 0:
                out.append((title, level, int(line[20:])))
    return out


def verify(title, page_text):
    """Does this heading's paragraph number start a line on the page?

    Top-level entries name a section rather than a paragraph and are taken
    on trust; everything else has to be found.
    """
    m = re.match(r'^([0-9]{1,2}(?:\.[0-9]{1,2}){1,3})\s', title)
    if not m:
        return True
    want = m.group(1)
    for line in page_text.split('\n'):
        h = HEADING.match(line)
        if h and h.group(1) == want:
            return True
    return False


def parse_list(pages, first, last):
    """One of the front-matter lists, as number -> title.

    An entry is a number, a title and a dotted leader ending in the printed
    folio. A title too long for the line wraps, so lines are accumulated
    until the leader turns up.
    """
    out, cur = {}, None
    for page in pages[first - 1:last]:
        for line in page.split('\n'):
            if FOOTER.search(line):
                continue
            m = LIST_NUM.match(line)
            if m:
                cur = m.group(1)
                out[cur] = m.group(2)
            elif cur and line.strip() and not line.strip().startswith(LIST_SKIP):
                out[cur] += ' ' + line.strip()
            if cur:
                m = LIST_END.match(out[cur])
                if m:
                    out[cur] = m.group(1)
                    cur = None
    return out


ODD_CAPTIONS = []


def parse_captions(pages, lists):
    """Where in the body each figure and table caption is printed.

    The line has to carry the right number and the beginning of the right
    title. Both halves are needed: prose cites figures by number too, and a
    sentence ending "... as shown in Figure 7-7." puts that number at the
    head of a line with the next sentence running on after it. Requiring the
    rest of the line to open the title as the list gives it rejects that and
    accepts the caption, which may be truncated by wrapping but never
    starts with something else.
    """
    out, seen, missing = [], set(), []
    odd = ODD_CAPTIONS
    for i, page in enumerate(pages, 1):
        for n, line in enumerate(page.split('\n')):
            m = CAPTION.match(line)
            # Captions are centred, so indented; prose citing a figure at
            # the head of a line is not.
            if not m or len(m.group(1)) < 3:
                continue
            kind, num, text = m.group(2), m.group(3), m.group(4)
            if '.' in num:
                num = num.replace('.', '-')
                note = ('%s %s is captioned with a full stop, "%s"'
                        % (kind, num, m.group(3)))
                if note not in odd:
                    odd.append(note)
            if (kind, num) in seen:
                continue
            title = TITLE_FROM_BODY.get((kind, num)) or lists[kind].get(num)
            # A footnote marker can be set solid against the end of a
            # caption - "Bit Field Execution Times1".
            text = re.sub(r'(?<=[a-z])\d$', '', text)
            if title is None or not fold(title).startswith(fold(text)[:24]):
                continue
            seen.add((kind, num))
            out.append((kind, num, i, n, title))
    for kind in ('Figure', 'Table'):
        for num in lists[kind]:
            if (kind, num) not in seen and (kind, num) not in STALE_LIST:
                missing.append((kind, num))
    return out, missing


def main():
    pages = pages_of(SRC)
    assert len(pages) == 416, len(pages)
    folios = read_folios(pages)

    outline = read_outline()
    placed, rejected = [], []
    for title, level, page in outline:
        number = OUTLINE_MISNUMBERED.get(title)
        if number and verify(number + ' x', pages[page - 1]):
            placed.append((title, level, page))
            print('   misnumbered: "%s" - the page prints %s' % (title, number))
        elif verify(title, pages[page - 1]):
            placed.append((title, level, page))
        else:
            rejected.append((title, page))
    print('outline: %d bookmarks, %d verified against the page they claim, '
          '%d unverified' % (len(outline), len(placed), len(rejected)))
    for title, page in rejected:
        print('   unverified: %-58s PDF page %d' % (title[:58], page))

    lists = {'Figure': parse_list(pages, 17, 20),
             'Table': parse_list(pages, 21, 24)}
    caps, missing = parse_captions(pages, lists)
    print('captions: %d listed in the front matter (%d figures, %d tables), '
          '%d located in the body, %d not found'
          % (len(lists['Figure']) + len(lists['Table']), len(lists['Figure']),
             len(lists['Table']), len(caps), len(missing)))
    for kind, num in missing:
        print('   not found: %s %s' % (kind, num))
    for line in ODD_CAPTIONS:
        print('   %s' % line)
    for (kind, num), title in TITLE_FROM_BODY.items():
        print('   %s %s titled from the body: the list prints "%s"'
              % (kind, num, lists[kind].get(num, 'nothing')))
    print('   the list of illustrations still gives Section 12\'s old figures: %s'
          % ', '.join(n for k, n in sorted(STALE_LIST, key=lambda x: int(x[1][3:]))))

    strange = sorted(p for p, f in folios.items()
                     if p not in FOLIO_OVERRIDE and '-' in f
                     and not re.fullmatch(r'(?:[0-9]{1,2}|[A-E]|INDEX)-[0-9]{1,2}', f))
    if strange:
        print('   odd folios: %s' % strange)

    total, nmarks = 0, 0
    for slug, first, last, root in PARTS:
        dest = os.path.join(HERE, slug + '.pdf')
        subprocess.run(['pdftk', SRC, 'cat', '%d-%d' % (first, last),
                        'output', dest], check=True)

        marks = [(root, 1, 1, (-2, -1))]
        for title, level, page in placed:
            # Every level-1 entry of the source outline names one of these
            # parts, and becomes that part's root rather than an entry in it.
            if first <= page <= last and level > 1:
                marks.append((title, level, page - first + 1, (-1, 0)))
        for kind, num, page, line, title in caps:
            if first <= page <= last:
                marks.append(('%s %s. %s' % (kind, num, title), 9,
                              page - first + 1, (line, 1)))

        # Captions hang off the heading above them rather than off each
        # other, so a run of figures does not staircase away to the right.
        marks.sort(key=lambda m: (m[2], m[3]))
        heading, fixed = 1, []
        for t, lv, pg, _ in marks:
            if lv == 9:
                lv = heading + 1
            else:
                lv = min(lv, heading + 1)
                heading = lv
            fixed.append((t, lv, pg))

        data = ['InfoBegin', 'InfoKey: Title',
                'InfoValue: %s - %s' % (TITLE, root)]
        for t, lv, pg in fixed:
            data += ['BookmarkBegin', 'BookmarkTitle: %s' % t,
                     'BookmarkLevel: %d' % lv, 'BookmarkPageNumber: %d' % pg]
        with tempfile.NamedTemporaryFile('w', suffix='.txt', delete=False) as fh:
            fh.write('\n'.join(data) + '\n')
            info = fh.name
        try:
            subprocess.run(['pdftk', dest, 'update_info_utf8', info,
                            'output', dest + '.tmp'], check=True)
        finally:
            os.unlink(info)
        os.replace(dest + '.tmp', dest)

        n = int(re.search(r'NumberOfPages: (\d+)',
                          subprocess.run(['pdftk', dest, 'dump_data'],
                                         capture_output=True,
                                         text=True).stdout).group(1))
        assert n == last - first + 1, (slug, n)
        total += n
        nmarks += len(fixed)
        print('%-58s pp %3d-%3d  %3d pages  %3d bookmarks'
              % (slug + '.pdf', first, last, n, len(fixed)))
    print('total %d pages (source has 416), %d bookmarks (source has %d)'
          % (total, nmarks, len(outline)))

    # Rebuilding the parts drops the published errata attached to them.
    errata = os.path.join(HERE, 'make-errata.py')
    if os.path.exists(errata) and all(
            os.path.exists(os.path.join(os.path.dirname(HERE), f))
            for f in ('MC68060DE.pdf', 'MC68060UMAD.pdf')):
        sys.stdout.flush()
        subprocess.run([sys.executable, errata], check=True)
    else:
        print('errata documents not found - parts left without their comments')


if __name__ == '__main__':
    if not os.path.exists(SRC):
        sys.exit('%s not found - see the root README for how to identify it' % SRC)
    main()
