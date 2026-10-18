#!/usr/bin/env python3
"""Split MC68040UM.pdf into one PDF per section, keeping and extending its outline.

Like the MC68020 manual, this one has a real text layer and arrives with an
outline of its own - 333 usable bookmarks, down to the third heading level.
Two things are done with it:

  * the outline is carried into the parts and remapped to the new page
    numbering, with each entry verified against the page it claims by
    finding its paragraph number at the head of a line there;
  * the figure and table captions are added, so each part can be navigated
    to a particular diagram. The titles come from the front-matter lists and
    the pages from the body, for the reasons given in README.md.

The source outline has a 334th entry, "040UM.pdf", pointing at page 0 - a
file name left behind by whoever built it. It names no page and is dropped.
"""
import os
import re
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), 'MC68040UM.pdf')

TITLE = "M68040 User's Manual"

# ---------------------------------------------------------------- parts -----
# (slug, first PDF page, last PDF page, bookmark root title). The boundaries
# are the manual's own top-level bookmarks; pages 1-2 come before the first
# of them and make up the front matter.
PARTS = [
    ('00-front-matter',                         1,   3, 'Front Matter'),
    ('01-table-of-contents',                    4,  14, 'Table of Contents'),
    ('02-list-of-illustrations',               15,  19, 'List of Illustrations'),
    ('03-list-of-tables',                      20,  21, 'List of Tables'),
    ('04-section-01-introduction',             22,  41, 'Sec. 1 - Introduction'),
    ('05-section-02-integer-unit',             42,  49, 'Sec. 2 - Integer Unit'),
    ('06-section-03-memory-management-unit',   50,  84,
     'Sec. 3 - Memory Management Unit'),
    ('07-section-04-instruction-and-data-caches', 85, 102,
     'Sec. 4 - Instruction and Data Caches'),
    ('08-section-05-signal-description',      103, 119,
     'Sec. 5 - Signal Description'),
    ('09-section-06-jtag-test-access-port',   120, 142,
     'Sec. 6 - IEEE 1149.1A Test Access Port (JTAG)'),
    ('10-section-07-bus-operation',           143, 213, 'Sec. 7 - Bus Operation'),
    ('11-section-08-exception-processing',    214, 244,
     'Sec. 8 - Exception Processing'),
    ('12-section-09-floating-point-unit',     245, 291,
     'Sec. 9 - Floating-Point Unit'),
    ('13-section-10-instruction-timings',     292, 328,
     'Sec. 10 - Instruction Timings'),
    ('14-section-11-electrical-and-thermal-characteristics', 329, 350,
     'Sec. 11 - MC68040 Electrical and Thermal Characteristics'),
    ('15-section-12-ordering-information-and-mechanical-data', 351, 360,
     'Sec. 12 - Ordering Information and Mechanical Data'),
    ('16-appendix-a-mc68lc040',               361, 376, 'Appx. A - MC68LC040'),
    ('17-appendix-b-mc68ec040',               377, 396, 'Appx. B - MC68EC040'),
    ('18-appendix-c-mc68040v-and-mc68ec040v', 397, 427,
     'Appx. C - MC68040V and MC68EC040V'),
    ('19-appendix-d-m68000-family-summary',   428, 431,
     'Appx. D - M68000 Family Summary'),
    ('20-appendix-e-floating-point-emulation', 432, 435,
     'Appx. E - Floating-Point Emulation'),
    ('21-index',                              436, 442, 'Index'),
]

# Pages 1-2 are the cover and the title page and carry no footer.
FOLIO_OVERRIDE = {1: '', 2: ''}

# The number's separator is a hyphen everywhere but one place: Table 10-1 is
# captioned "Table 10.1." in the body. Both are accepted and the full stop is
# reported.
CAPTION = re.compile(r'^(\s+)(Figure|Table)\s+([0-9A-Z]{1,2}[-.][0-9]{1,2})\.\s*(.*?)\s*$')

# Where the front-matter list and the body caption disagree on the words of a
# title, the body's wording is used, because it is what the reader sees at the
# figure. The list gives the floating-point package as "MC68040FPSP"; the
# body, the rest of this manual and the programmer's reference manual all
# call it M68040FPSP.
TITLE_FROM_BODY = {('Table', 'E-2'): 'M68040FPSP Floating-Point Instructions'}

# The source outline numbers one heading wrongly. It points at the right page,
# so it is kept, as printed, and verified against the number the page carries.
OUTLINE_MISNUMBERED = {'5.5.4 Memory Inhibit': '5.5.2'}
LIST_NUM = re.compile(r'^\s*([0-9A-Z]{1,2}-[0-9]{1,2})\s+(\S.*?)\s*$')
LIST_END = re.compile(r'^(.*?)\s*\.{3,}\s*[0-9A-Z]+-[0-9]+\s*$')
LIST_SKIP = ('Figure', 'Table', 'Paragraph', 'Number', 'Title', 'Page',
             'For More', 'Go to', 'Freescale')

# The front-matter lists are set in a font the extraction reads correctly;
# the body pages are not, and render the same characters as whatever the
# MacRoman or Symbol code point happens to be in Latin-1. Comparing a body
# line with a list title means putting the list title back into the body's
# spelling first. Whitespace goes too: the overbar font leaves a gap before
# the comma in "DSACK1/DSACK0 , BERR" and none in "tAVDV".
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

    An entry pointing at page 0 names no page - the stray "040UM.pdf" - and
    is left out.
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
            if not m or len(m.group(1)) < 8:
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
            if title is None or not fold(title).startswith(fold(text)[:24]):
                continue
            seen.add((kind, num))
            out.append((kind, num, i, n, title))
    for kind in ('Figure', 'Table'):
        for num in lists[kind]:
            if (kind, num) not in seen:
                missing.append((kind, num))
    return out, missing


def main():
    pages = pages_of(SRC)
    assert len(pages) == 442, len(pages)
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

    lists = {'Figure': parse_list(pages, 15, 19),
             'Table': parse_list(pages, 20, 21)}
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
              % (kind, num, lists[kind][num]))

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
    print('total %d pages (source has 442), %d bookmarks (source has %d)'
          % (total, nmarks, len(outline)))

    # Rebuilding the parts drops the published errata attached to them.
    errata = os.path.join(HERE, 'make-errata.py')
    if all(os.path.exists(os.path.join(os.path.dirname(HERE), f))
           for f in ('MC68040-User-Manual-Errata.pdf', 'MC68040DE_D.txt')):
        sys.stdout.flush()
        subprocess.run([sys.executable, errata], check=True)
    else:
        print('errata documents not found - parts left without their comments')


if __name__ == '__main__':
    if not os.path.exists(SRC):
        sys.exit('%s not found - see the root README for how to identify it' % SRC)
    main()
