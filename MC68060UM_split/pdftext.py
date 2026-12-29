"""Read the text of one page of MC68060UM.pdf as positioned tokens.

Shared by make-spec-csv.py and make-figure-pages.py. The text is rebuilt
from mutool's character stream rather than taken from pdftotext, because
the stream carries the font and the size of every glyph: the size is what
separates a footnote marker set solid against a specification number from
the number itself, and the font is what identifies the glyphs that do not
decode to what is printed.

Section 12 was set apart from the rest of the manual, with a font whose
encoding is Mac Roman; read as Latin-1, its dashes, quotes and apostrophes
arrive as capital letters with accents. decode() maps them back, together
with the Symbol font's Greek letters.
"""
import os
import re
import statistics
import subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(os.path.dirname(HERE), 'MC68060UM.pdf')

CHAR = re.compile(r'<char quad="([\d.-]+) ([\d.-]+) [\d.-]+ [\d.-]+ '
                  r'[\d.-]+ [\d.-]+ ([\d.-]+) ([\d.-]+)"[^>]*c="([^"]*)"')
FONT = re.compile(r'<font name="([^"]+)" size="([\d.]+)"')
LINE = re.compile(r'<line [^>]*dir="([\d.-]+) ([\d.-]+)"')
FURNITURE = ()
ENTITY = {'&amp;': '&', '&lt;': '<', '&gt;': '>', '&quot;': '"', '&apos;': "'"}

# Mac Roman punctuation read as Latin-1.
MACROMAN = {'\u00d0': '\u2013', '\u00d1': '\u2014', '\u00d5': '\u2019',
            '\u00d2': '\u201c', '\u00d3': '\u201d'}
# The Symbol font's letters, which decode as the Latin letters in the same
# slots: "mA" is printed µA, "qJC" is printed θJC.
SYMBOL = {'m': '\u00b5', 'q': '\u03b8'}


def decode(raw, font):
    """One character of the stream, as the manual prints it - or means it.

    The one correction that is not a decoding is the glyph after "IPL" in
    specification 41d: it is the Symbol font's "approximately equal" sign,
    and the page really does print IPL≈, where specification 42d prints
    IPLx in the overbar font. It is transcribed as x; see README.md.
    """
    raw = ENTITY.get(raw, raw)
    ch = chr(int(raw[3:-1], 16)) if raw.startswith('&#x') else raw
    if font.startswith('Symbol'):
        if ch == '\u00bb':
            return 'x'
        return SYMBOL.get(ch, ch)
    if ch == '\ufffd':
        return ' '
    return MACROMAN.get(ch, ch)


def text_of(tokens):
    """The line as text, with subscripts set solid against what they modify."""
    out = ''
    for x0, x1, text, kind, *_ in tokens:
        if out and not (kind == 'sub' and not out.endswith(' ')):
            out += ' '
        out += text
    return out.strip()


def lines_of(page):
    """One page as lines of tokens, each (x0, x1, text, kind, y).

    Characters are gathered into lines by their baseline and then into
    tokens by the gap between them. kind is "sup" for a token set higher
    than the line, "sub" for one set smaller and not raised,
    and empty otherwise. That is what separates the footnote marker of
    "113" - specification 11, note 3 - from the number it is set against.
    y is the token's own baseline, which can differ from its line's: the
    tables below need it to put each fragment back in the right row.
    """
    xml = subprocess.run(['mutool', 'draw', '-F', 'stext', '-o', '-', SRC,
                          str(page)], capture_output=True, text=True,
                         check=True).stdout
    chars, font, size, upright = [], '', 0.0, True
    for line in xml.split('\n'):
        m = LINE.search(line)
        if m:
            upright = abs(float(m.group(1)) - 1.0) < 0.01 \
                and abs(float(m.group(2))) < 0.01
        m = FONT.search(line)
        if m:
            font, size = m.group(1), float(m.group(2))
        m = CHAR.search(line)
        if m and upright:
            x0, y0, x1, y1 = (float(m.group(i)) for i in (1, 2, 3, 4))
            text = decode(m.group(5), font)
            if text.strip():
                chars.append((y1, x0, x1, text, size))

    chars.sort(key=lambda c: (round(c[0], 1), c[1]))
    rows = []
    for c in chars:
        # 3.6 pt, because a footnote marker is set 3 pt above the number it
        # belongs to and has to join that line; the lines of a wrapped
        # characteristic are 9 pt apart.
        if rows and abs(c[0] - rows[-1][0][0]) <= 3.6:
            rows[-1].append(c)
        else:
            rows.append([c])

    out = []
    for row in rows:
        row.sort(key=lambda c: c[1])
        # against the median, not the maximum: an asterisk in front of a
        # specification number is set larger than the text it sits
        # in front of, and would otherwise make the whole line look small.
        big = statistics.median(c[4] for c in row)
        base = statistics.median(c[0] for c in row if c[4] >= big - 0.5)
        tokens, cur = [], None
        for y1, x0, x1, text, size in row:
            # This manual sets its footnote markers at full size and only
            # raises them, by 3 pt, so the baseline alone decides "sup". A
            # subscript is smaller and not raised.
            kind = ''
            if y1 < base - 1.5:
                kind = 'sup'
            elif size < big - 0.5:
                kind = 'sub'
            if cur and x0 - cur[1] < 1.6 and cur[3] == kind:
                cur = (cur[0], x1, cur[2] + text, kind, cur[4])
            else:
                if cur:
                    tokens.append(cur)
                cur = (x0, x1, text, kind, y1)
        if cur:
            tokens.append(cur)
        # A subscript is part of the word it follows - "V" and "IH" are one
        # symbol - so it is folded in. A superscript is a footnote marker
        # and stays a token of its own.
        folded = []
        for t in tokens:
            if t[3] == 'sub' and folded and t[0] - folded[-1][1] < 3.0:
                folded[-1] = (folded[-1][0], t[1], folded[-1][2] + t[2],
                              folded[-1][3], folded[-1][4])
            else:
                folded.append(t)
        tokens = folded
        if not any(f in text_of(tokens) for f in FURNITURE):
            out.append(tokens)
    return out


