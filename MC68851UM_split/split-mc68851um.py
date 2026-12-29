#!/usr/bin/env python3
"""Split the MC68851 PMMU user's manual into one PDF per section, with an outline.

The source is a 356-page paper scan with an OCR text layer and no outline at
all, so every bookmark here is rebuilt from the document itself:

  * paragraph headings come from the table of contents (PDF pages 5-14).  The
    printed folio of every body page was read back from the page's own running
    footer where the scan kept it, so "12-4" -> PDF page 248 is measured, not
    assumed; each entry is then verified by finding its paragraph number at the
    head of a line on the page it claims.
  * figure and table captions take their titles from the two front-matter
    lists, which set each on one line where the body wraps and runs captions
    side by side; each is then located on its body page and the two compared,
    so a caption bookmark points at the caption itself.  Where the list
    misprints a title the body has right, the body's wording is used.
  * the twelve instruction descriptions of Appendix A come from the running
    headers on PDF pages 261-284.
  * the nine timing diagrams of Section 12 are printed on foldout sheets bound
    after Appendix C; each gets its own bookmark.
"""
import difflib, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), 'MC68851_PMMU_Users_Manual_3ed_1988.pdf')
OUT = HERE
TOTAL = 356

# ---------------------------------------------------------------- parts -----
# (slug, first PDF page, last PDF page, bookmark root title)
PARTS = [
    ('00-front-matter',                         1,   4, 'Front Matter'),
    ('01-table-of-contents',                    5,  14, 'Table of Contents'),
    ('02-list-of-illustrations',               15,  19, 'List of Illustrations'),
    ('03-list-of-tables',                      20,  20, 'List of Tables'),
    ('04-section-01-introduction',             21,  30, 'Sec. 1 - Introduction'),
    ('05-section-02-overview-of-system-operation', 31, 36,
     'Sec. 2 - Overview of System Operation'),
    ('06-section-03-signal-description',       37,  46, 'Sec. 3 - Signal Description'),
    ('07-section-04-bus-operation-description', 47, 114,
     'Sec. 4 - Bus Operation Description'),
    ('08-section-05-address-translation',     115, 146, 'Sec. 5 - Address Translation'),
    ('09-section-06-instruction-set-processor', 147, 164,
     'Sec. 6 - Instruction Set Processor'),
    ('10-section-07-protection',              165, 182, 'Sec. 7 - Protection'),
    ('11-section-08-breakpoints',             183, 188, 'Sec. 8 - Breakpoints'),
    ('12-section-09-coprocessor-interface',   189, 222, 'Sec. 9 - Coprocessor Interface'),
    ('13-section-10-access-level-control-interface', 223, 230,
     'Sec. 10 - Access Level Control Interface'),
    ('14-section-11-operation-timings',       231, 244, 'Sec. 11 - Operation Timings'),
    ('15-section-12-electrical-specifications', 245, 256,
     'Sec. 12 - Electrical Specifications'),
    ('16-section-13-ordering-information-and-mechanical-data', 257, 258,
     'Sec. 13 - Ordering Information and Mechanical Data'),
    ('17-appendix-a-instruction-set',         259, 288, 'Appendix A - Instruction Set'),
    ('18-appendix-b-hardware-considerations', 289, 310,
     'Appendix B - Hardware Considerations'),
    ('19-appendix-c-software-considerations', 311, 335,
     'Appendix C - Software Considerations'),
    ('20-tab-index-and-colophon',             336, 336, 'Tab Index and Colophon'),
    ('21-timing-diagram-foldouts',            337, 354, 'Timing Diagram Foldouts'),
    ('22-back-matter',                        355, 356, 'Back Matter'),
]

# Section -> PDF page carrying its page 1.  Checked against every running
# footer the scan kept (see read_folios); appendix C ends on C-25.
SEC_START = {'1': 21, '2': 31, '3': 37, '4': 47, '5': 115, '6': 147, '7': 165,
             '8': 183, '9': 189, '10': 223, '11': 231, '12': 245, '13': 257,
             'A': 259, 'B': 289, 'C': 311}
SEC_END = {'C': 335}

# The foldouts: Figures 12-3 to 12-11, one per sheet, each sheet followed by
# its blank reverse.  (PDF page, figure, folio printed under the caption);
# the caption itself comes from the List of Illustrations, which gives the
# same folio, and was checked on each sheet's image.
FOLDOUTS = [(337 + 2 * i, '12-%d' % (3 + i), 'Foldout-%d' % (1 + i)) for i in range(9)]

# --------------------------------------------------------- instructions -----
# first PDF page -> (mnemonic, title as printed in the running header).  Each
# is checked against the page's first lines; a description runs until the
# next one starts, and each later page repeats the header.
INSTRUCTIONS = [
    (261, 'PBcc',     'Branch on PMMU Condition'),
    (262, 'PDBcc',    'Test, Decrement, and Branch'),
    (264, 'PFLUSH, PFLUSHA, PFLUSHS', 'Invalidate Entries in the ATC'),
    (266, 'PFLUSHR',  'Invalidate ATC and RPT Entries'),
    (267, 'PLOAD',    'Load an Entry into the ATC'),
    (269, 'PMOVE',    'Move PMMU Register'),
    (272, 'PRESTORE', 'PMMU Restore Function'),
    (274, 'PSAVE',    'PMMU Save Function'),
    (276, 'PScc',     'Set on PMMU Condition'),
    (278, 'PTEST',    'Get Information About Logical Address'),
    (281, 'PTRAPcc',  'Trap on PMMU Condition'),
    (283, 'PVALID',   'Validate a Pointer'),
]

# ------------------------------------------------------------ TOC parsing ---
TAIL = re.compile(r'([0-9ABC8]{1,2})\s*[-–—]\s*([0-9IlOS]{1,3})\s*[\'".,]?$')
NUM = re.compile(r'^[0-9ABC][0-9A-Za-z.,:;\-]*$')
DIGIT = str.maketrans({'I': '1', 'l': '1', 'O': '0', 'o': '0', 'S': '6'})

# Paragraph numbers the scan or the typesetter got wrong in the contents.
# Each was settled by the heading printed on the body page.
NUM_FIX = {
    # the contents print 4.2.3.4.1 between 4.3.2.4 and 4.3.2.4.2; the body
    # page (4-32) heads it 4.3.2.4.1
    ('4.2.3.4.1', 'Bus Error Operation'): '4.3.2.4.1',
    ('9.-1', 'Coprocessor Interface Signal Connection'): '9.1',
}


def norm_num(raw, title, sec):
    t = raw.replace(',', '.').replace(':', '.').replace(';', '.').rstrip('.')
    t = re.sub(r'(?<=\.)S\b', '6', t)          # "C.S" for C.6, "C.5.3.S"
    t = re.sub(r'(?<=\.)S(?=\.)', '6', t)
    t = t.replace('BA', 'B.4')                  # "BA" for B.4
    if sec in 'BC' and t[:1] == '8':            # the scan reads B as 8
        t = sec + t[1:]
    t = NUM_FIX.get((t, title), t)
    return t


def parse_toc(text):
    """Yield [paragraph number, title, printed section, printed page]."""
    out, pending, cur = [], None, None
    for line in text.split('\n'):
        s = re.sub(r'\s+', ' ', line).strip()
        if not s:
            continue
        m = re.match(r'^(?:Section (\d+)|Appendix ([ABC]))$', s)
        if m:
            cur, pending = m.group(1) or m.group(2), None
            continue
        if re.match(r'^(TABLE OF CONTENTS|\(Continued\)|\(Concluded\)|Paragraph|'
                    r'Number|MC680|MOTOROLA|[ivx]+$)', s):
            continue

        # numbers the scan split or lost: "6: 1.3.4", "BA" for B.4, "C.S" for C.6
        s = re.sub(r'^(\d+)[:.;]\s+(?=\d)', r'\1.', s)
        s = re.sub(r'^BA(?= )', 'B.4', s)
        s = re.sub(r'^C\.S(?= )', 'C.6', s)

        body, page = s, None
        m = TAIL.search(s)
        if m:
            ps = m.group(1)
            if cur in ('B', 'C') and ps in ('8', 'B', 'C'):
                ps = cur
            page = (ps, int(m.group(2).translate(DIGIT)))
            body = s[:m.start()]
        body = body.strip(' .;:"\'')

        parts = body.split(' ', 1)
        if len(parts) == 2 and NUM.match(parts[0]) and re.search(r'\d', parts[0]):
            title = re.sub(r'\s+', ' ', re.sub(r'\.{2,}|(?<=[a-z]) \.(?= )', ' ',
                                               parts[1])).strip(' .;:_"\'')
            num = parts[0]
            if page:
                out.append([num, title, cur, page[0], page[1]])
                pending = None
            else:
                pending = [num, title, cur]           # title wrapped to next line
        elif pending is not None:
            extra = re.sub(r'\s+', ' ', re.sub(r'\.{2,}', ' ', body)).strip(' .')
            if extra:
                pending[1] = (pending[1] + ' ' + extra).strip()
            if page:
                out.append(pending + [page[0], page[1]])
                pending = None
    res = []
    for num, title, cur, ps, pp in out:
        title = tidy(title)
        res.append([norm_num(num, title, cur), title, ps, pp])
    return res


# OCR substitutions inside words.  Each is a reading the scan makes repeatedly
# (0 for D and O, 5 or S for 6, l for I) and none is ambiguous in context.
WORD_FIX = [
    (r'\bMCS8851\b', 'MC68851'), (r'\bMe68851\b', 'MC68851'),
    (r'\bPVALlD\b', 'PVALID'), (r'\bLlU\b', 'L/U'), (r'\bA"ocation\b', 'Allocation'),
    (r'\bSigna\'i\b', 'Signal'), (r'\bProtocoL\b', 'Protocol'),
    (r'\bOSACKO\b', 'DSACK0'), (r'\bOSACK1\b', 'DSACK1'), (r'\bOBOIS\b', 'DBDIS'),
    (r'\(OS\)', '(DS)'), (r'\bFCO\b', 'FC0'), (r'\bAO\b', 'A0'), (r'\bDO\b', 'D0'),
    (r'\bSIZO\b', 'SIZ0'), (r'\b031\b', 'D31'), (r'\bBADO\b', 'BAD0'),
    (r'\bBACO\b', 'BAC0'), (r'\(\$OA\)', '($0A)'), (r'\(\$OC\)', '($0C)'),
    (r'\(\$OE\)', '($0E)'), (r'\bPA31 \)', 'PA31)'), (r'\bCALLM·', 'CALLM'),
    (r'\bPrimtiive\b', 'Primitive'), (r'\bLevel\b(?= Protection Mechanism)', 'Level'),
    (r'\bSelecti ng\b', 'Selecting'), (r'\bDescri pto r\b', 'Descriptor'),
    (r'\bPoi nter\b', 'Pointer'), (r'\bFu nction\b', 'Function'),
    (r'\bLooku p\b', 'Lookup'), (r'\bLocki ng\b', 'Locking'),
    (r'\bthe Land SG\b', 'the L and SG'), (r'\(ea\)', '<ea>'), (r'\bUse of the Land\b', 'Use of the L and'),
    (r'\bAccess level\b', 'Access Level'),
]

TITLE_FIX = {
    # (D0) is a bus-configuration bit; the contents print the bare signal
    # name as the heading of 4.1.2.1, and so does the body page.
    'DO': 'D0',
    'Thermal Characteristics - PGA Package': 'Thermal Characteristics — PGA Package',
    'AC Electrical Specifications - Clock Input': 'AC Electrical Specifications — Clock Input',
    'AC Electrical Specifications - All Bus Operations':
        'AC Electrical Specifications — All Bus Operations',
}


def tidy(title):
    for bad, good in WORD_FIX:
        title = re.sub(bad, good, title)
    title = re.sub(r'\s+([,;:)])', r'\1', title)
    title = re.sub(r'\(\s+', '(', title)
    title = re.sub(r'\s+', ' ', title).strip(' ,;:')
    title = re.sub(r'(?<![A-Z])\.$', '', title)          # but keep "O.S."
    return TITLE_FIX.get(title, title)


def lead_number(line):
    """The paragraph-number-like run at the head of a line, or ''."""
    t = line.strip()
    t = re.sub(r'^(?:II|I|•|\.\.|[^0-9A-Za-z\s]{1,3})\s+', '', t)  # stray tab marks
    m = re.match(r'^([0-9ABC8](?:[0-9.,:;\-SOolI]| (?=[0-9.]))*)', t)
    if not m:
        return ''
    s = m.group(1)
    # a trailing O/l/I/S is a digit only when a letter does not follow it,
    # so that "6.1.8.6 Invalid" does not read as 6.1.8.61
    if re.match(r'[A-Za-z]', t[m.end():m.end() + 1]):
        s = re.sub(r'[SOolI]+$', '', s)
    return s


# what a character of a printed paragraph number may come back as
READS = {'0': '0Oo', '1': '1lI', '5': '5S', '6': '6S', '8': '8S'}


def verify(num, page_text, sec):
    """The line on this page headed by paragraph number `num`, or None.

    The scan reads 5, 6 and 8 all as S, 0 as O and 1 as l, and splits numbers
    at the dot, so the comparison is digit by digit over what each printed
    digit can come back as.
    """
    want = num[1:] if sec in 'ABC' else num
    want = re.sub(r'[^0-9]', '', want)
    for i, line in enumerate(page_text.split('\n')):
        s = lead_number(line)
        if not s:
            continue
        if sec in 'ABC':
            if s[0] not in (sec, '8' if sec == 'B' else sec):
                continue
            s = s[1:]
        got = re.sub(r'[^0-9SOolI]', '', s)
        if len(got) not in (len(want), len(want) + 1):
            continue                    # +1: "6.1.30perand" - the title ran in
        if all(g in READS.get(w, w) for w, g in zip(want, got)):
            return i
    return None


def locate(num, claimed, pages, sec):
    """(PDF page, line) the heading is really on, or None."""
    for pg in [claimed] + [claimed + d for d in (1, -1, 2, -2)]:
        if SEC_START[sec] <= pg <= TOTAL:
            line = verify(num, pages[pg - 1], sec)
            if line is not None:
                return pg, line
    return None


# -------------------------------------------------------- caption parsing ---
# Captions are taken from the List of Illustrations and the List of Tables,
# whose OCR is clean, and then *located and checked* on the body: every entry
# must be found as a caption - indented, not prose - on the page the list
# gives (or the page after, for the two-page foldout-style figures 4-43 and
# 4-44).  Where the printed caption on the body page words a title differently
# from the list, the body wins, as it is what a reader turns to; each such
# case is in BODY_WINS and was read off the page image.

LIST_LINE = re.compile(r'^(1?[0-9]{1,2}|[ABC8])\s*[-~]\s*([0-9]{1,2})\s*\.?\s+(.*)$')
LIST_TAIL = re.compile(r'\s((?:[0-9]{1,2}|[ABC8])\s*[-~]\s*\.?[0-9lIOS]{1,3}'
                       r'(?:/[0-9]{1,2}-[0-9]{1,3})?|Foldout-\d)\s*$')

# (kind, number) -> title as printed on the body page, where it differs in
# wording from the front-matter list.  Read off the page images.
BODY_WINS = {
    # the list says "Single Buffering"
    ('Figure', '4-42'): 'Example of Signal Buffering Requirements for Support of '
                        'Concurrent Logical and Physical Bus Activity',
    # the list says "Access Register Status Code"
    ('Table', '10-2'): 'Access Status Register Code',
}

# Misprints in the lists, settled by the body caption, which has them right
# ("Primtiive", "Primtive", "Compuation"), and OCR damage to the lists.
LIST_FIX = [
    (r'\bPrimtiive\b', 'Primitive'), (r'\bPrimtive\b', 'Primitive'),
    (r'\bCompuation\b', 'Computation'), (r'\bR~ad\b', 'Read'),
    (r'\bModeL\b', 'Model'), (r"\bLong'", 'Long'), (r'\bUsing Sand WP\b', 'Using S and WP'),
    (r'\bCycle r MC68851\b', 'Cycle — MC68851'), (r'\bTerm ination\b', 'Termination'),
    (r'\b8us\b', 'Bus'), (r'\bFigure 8-2\b', 'Figure B-2'), (r' - (?=[A-Z])', ' — '),
]
# A list entry whose number the OCR misread; the page image shows 4-39.
LIST_NUM_FIX = {('Figure', '4-33', 'Physical Bus Arbitration During MC68851 Table Search'): '4-39'}

# Captions present on the body page but lost from its text layer; each was
# confirmed on the page image.
CAPTION_EXEMPT = {('Figure', '4-34'), ('Figure', '7-3'), ('Figure', '7-7')}


def parse_list(text, kind):
    """Yield (kind, number, title, folio) from a List of Illustrations/Tables."""
    out, pending, after12 = [], None, False
    for line in text.split('\n'):
        s = line.strip()
        if not s or re.match(r'^(LIST OF|\(Contin|\(Conclu|Figure|Table|Number|MC680|'
                             r'MOTOROLA|[ivx]+$|\. Page)', s):
            continue
        m = LIST_LINE.match(s)
        if m:
            sec = m.group(1)
            if sec == '112':                       # "112-6": a stray mark
                sec = '12'
            # the B appendix entries come after Section 12/A in the list and
            # are printed - or read - as 8-n
            if sec in ('12', 'A'):
                after12 = True
            elif sec == '8' and after12:
                sec = 'B'
            pending = [sec + '-' + m.group(2), m.group(3)]
        elif pending:
            pending[1] += ' ' + s
        else:
            continue
        t = LIST_TAIL.search(pending[1])
        if t:
            title = re.sub(r'\.{2,}.*$|\s\.[\s.]*$', '', pending[1][:t.start()])
            title = re.sub(r'\s+', ' ', title).strip(' .,;:\'~')
            for bad, good in LIST_FIX:
                title = re.sub(bad, good, title)
            title = tidy(title)
            num = LIST_NUM_FIX.get((kind, pending[0], title), pending[0])
            folio = re.sub(r'^8-', 'B-', t.group(1)) if num[0] == 'B' else t.group(1)
            folio = folio.replace('.', '')
            out.append((kind, num, title, folio))
            pending = None
    return out


CAP = re.compile(r'(Figure|Table)\s*([0-9ABC8]{1,2})\s*[-·.•‐~]\s*([0-9IlOS]{1,3})'
                 r'\s*[.,]\s+(\S.*?)(?=\s{3,}(?:Figure|Table)\b|\s*$)')


def body_captions(pages, folio_section):
    """(kind, number) -> [(PDF page, line, text)] for every caption-like line.

    A caption is indented; prose that opens "Figure 5-19 shows ..." starts at
    the left margin and has no full stop after the number.
    """
    out = {}
    for pdfpage, text in enumerate(pages, 1):
        sec = folio_section.get(pdfpage)
        if sec is None:
            continue
        for i, line in enumerate(text.split('\n')):
            for m in CAP.finditer(line):
                s = m.group(2).upper()
                if sec == 'B' and s == '8':
                    s = 'B'
                pre = line[:m.start()]
                # indented on its own, or the second of two side-by-side captions
                if s != sec or not (pre.endswith('   ') or (len(pre) >= 3 and
                                    len(pre.strip()) <= 3)):
                    continue
                num = '%s-%s' % (s, m.group(3).translate(DIGIT))
                out.setdefault((m.group(1), num), []).append((pdfpage, i, m.group(4)))
    return out


def similar(body, title):
    """Does an OCR'd body caption open the way the list title does?"""
    a = re.sub(r'[^a-z0-9]', '', body.lower())
    b = re.sub(r'[^a-z0-9]', '', title.lower())
    n = min(len(a), len(b), 20)
    return n >= 5 and difflib.SequenceMatcher(None, a[:n], b[:n]).ratio() >= 0.8


def folio_to_pdf(folio):
    f = folio.split('/')[0]
    if f.startswith('Foldout'):
        return FOLDOUTS[int(f.split('-')[1]) - 1][0]
    sec, n = f.split('-')
    return SEC_START[sec] + int(n.translate(DIGIT)) - 1


def read_folios(pages):
    """PDF page -> printed folio, from the running footers the scan kept."""
    out = {}
    for i, text in enumerate(pages, 1):
        lines = [l.strip() for l in text.split('\n') if l.strip()]
        tail = ' '.join(lines[-3:]) if lines else ''
        if 'MANUAL' not in tail.upper() and 'MOTOROLA' not in tail.upper():
            continue
        m = re.search(r'(?:^|\s)([0-9]{1,2}|[ABC8])\s*[-–·.]\s*([0-9lIO]{1,2})\s*$', tail)
        if m:
            out[i] = (m.group(1), int(m.group(2).translate(DIGIT)))
    return out


def main():
    pages = subprocess.run(['pdftotext', '-layout', SRC, '-'],
                           capture_output=True, text=True).stdout.split('\f')
    while pages and not pages[-1].strip():
        pages.pop()
    pages += [''] * (TOTAL - len(pages))
    assert len(pages) == TOTAL, len(pages)

    # ---- folios: every one the scan kept must agree with SEC_START --------
    order = list(SEC_START)
    folio_section, mismatched, read = {}, [], 0
    for k, sec in enumerate(order):
        last = SEC_START[order[k + 1]] - 1 if k + 1 < len(order) else SEC_END[sec]
        for pg in range(SEC_START[sec], last + 1):
            folio_section[pg] = sec
    for pg, (s, n) in read_folios(pages).items():
        if pg not in folio_section:
            continue
        sec = folio_section[pg]
        if s == '8' and sec == 'B':
            s = 'B'
        if (s, n) != (sec, pg - SEC_START[sec] + 1):
            mismatched.append((pg, '%s-%d' % (s, n), '%s-%d'
                               % (sec, pg - SEC_START[sec] + 1)))
        else:
            read += 1
    print('folios: %d of %d body pages read back and agree, %d disagree'
          % (read, len(folio_section), len(mismatched)))
    for r in mismatched:
        print('   PDF page %d reads %s, expected %s' % r)
    assert not mismatched

    # ---- paragraph headings ------------------------------------------------
    toc = parse_toc(subprocess.run(['pdftotext', '-layout', '-f', '5', '-l', '14',
                                    SRC, '-'], capture_output=True, text=True).stdout)
    entries, rejected, moved = [], [], []
    for num, title, psec, ppage in toc:
        if psec not in SEC_START:
            rejected.append((num, title, 'unknown section %s' % psec))
            continue
        claimed = SEC_START[psec] + ppage - 1
        where = locate(num, claimed, pages, psec)
        if where is None:
            rejected.append((num, title, 'not found on PDF page %d' % claimed))
            continue
        pdfpage, line = where
        if pdfpage != claimed:
            moved.append((num, title, '%s-%d claimed, found on %s-%d'
                          % (psec, ppage, psec, ppage + pdfpage - claimed)))
        entries.append((num, title, pdfpage, line))
    print('table of contents: %d entries, %d placed, %d relocated, %d rejected'
          % (len(toc), len(entries), len(moved), len(rejected)))
    for r in moved:
        print('   relocated: %-11s %-52s %s' % r)
    for r in rejected:
        print('   rejected:  %-11s %-52s %s' % r)

    # ---- captions -----------------------------------------------------------
    lists = (parse_list(subprocess.run(['pdftotext', '-layout', '-f', '15', '-l', '19', SRC,
                                        '-'], capture_output=True, text=True).stdout, 'Figure')
             + parse_list(subprocess.run(['pdftotext', '-layout', '-f', '20', '-l', '20', SRC,
                                          '-'], capture_output=True, text=True).stdout, 'Table'))
    body = body_captions(pages, folio_section)
    caps, missing = [], []
    for kind, num, title, folio in lists:
        pg = folio_to_pdf(folio)
        line = 0
        if folio.startswith('Foldout'):
            # no text layer to speak of; the list must agree with FOLDOUTS
            assert (pg, num, folio) in FOLDOUTS, (num, folio)
        elif (kind, num) in CAPTION_EXEMPT:
            pass
        else:
            found = [h for h in body.get((kind, num), []) if h[0] in (pg, pg + 1)
                     and similar(h[2], BODY_WINS.get((kind, num), title))]
            if not found:
                missing.append((kind, num, folio))
                continue
            pg, line = found[0][0], found[0][1]
        caps.append((kind, num, pg, line, BODY_WINS.get((kind, num), title)))
    nfig = sum(1 for c in caps if c[0] == 'Figure')
    print('captions: %d listed (%d figures, %d tables), %d located on the body page, '
          '%d by eye, %d on foldouts, %d not found'
          % (len(lists), nfig, len(caps) - nfig,
             len(caps) - len(CAPTION_EXEMPT) - len(FOLDOUTS), len(CAPTION_EXEMPT),
             len(FOLDOUTS), len(missing)))
    for r in missing:
        print('   not found: %s %s (list: %s)' % r)
    assert not missing

    # ---- instruction descriptions -------------------------------------------
    for pg, mn, title in INSTRUCTIONS:
        head = ' '.join(l for l in pages[pg - 1].split('\n')[:4])
        head = re.sub(r'\s+', ' ', head).replace('ATe', 'ATC')
        assert all(x in head for x in mn.split(', ')) and title in head, (pg, mn, head)
    print('instructions: %d descriptions, each confirmed by its running header'
          % len(INSTRUCTIONS))

    # ---- write the parts ----------------------------------------------------
    os.makedirs(OUT, exist_ok=True)
    total, nmarks = 0, 0
    for slug, first, last, root in PARTS:
        dest = os.path.join(OUT, slug + '.pdf')
        subprocess.run(['pdftk', SRC, 'cat', '%d-%d' % (first, last),
                        'output', dest], check=True)

        # (title, level, page, sort key).  Headings and captions both sort by
        # the line they sit on, so a figure lands under the heading above it.
        marks = [(root, 1, 1, (-1, -1))]
        for num, title, pg, line in entries:
            if first <= pg <= last:
                marks.append(('%s %s' % (num, title), 1 + num.count('.'),
                              pg - first + 1, (line, 0)))
        if slug.startswith('17-appendix-a'):
            for i, (pg, mn, title) in enumerate(INSTRUCTIONS):
                # under A.3 Individual Instruction Descriptions
                marks.append(('%s - %s' % (mn, title), 3, pg - first + 1, (-1, i)))
        for kind, num, pg, line, title in caps:
            if first <= pg <= last:
                marks.append(('%s %s. %s' % (kind, num, title), 9,
                              pg - first + 1, (line, 1)))

        # captions hang off the heading they follow rather than off each other
        marks.sort(key=lambda m: (m[2], m[3]))
        heading, fixed = 1, []
        for t, lv, pg, _ in marks:
            if lv == 9:
                lv = heading + 1
            else:
                lv = min(lv, heading + 1)            # never skip an outline level
                heading = lv
            fixed.append((t, lv, pg))

        data = ['InfoBegin', 'InfoKey: Title',
                'InfoValue: MC68851 Paged Memory Management Unit User\'s Manual - %s'
                % root]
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
                                         capture_output=True, text=True).stdout).group(1))
        assert n == last - first + 1, (slug, n)
        total += n
        nmarks += len(fixed)
        print('%-58s pp %3d-%3d  %3d pages  %3d bookmarks'
              % (slug + '.pdf', first, last, n, len(fixed)))
    assert total == TOTAL
    print('total %d pages (source has %d), %d bookmarks' % (total, TOTAL, nmarks))




if __name__ == '__main__':
    if not os.path.exists(SRC):
        sys.exit('%s not found - see the root README for how to identify it' % SRC)
    main()
