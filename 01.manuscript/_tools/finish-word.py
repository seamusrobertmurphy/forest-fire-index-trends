#!/usr/bin/env python3
"""Finish a rendered Word file, so that Word opens it and every table has the house layout.

Quarto runs this after every render, through _quarto.yml, over each Word file the render wrote
and over the supplement and highlights files that the manuscript's own chunks build. By hand:
    python3 _tools/finish-word.py FILE.docx [more.docx ...]

Repairs. Quarto sets each captioned float in a one-cell table of its own. A data table placed last
in that cell has no paragraph after it, and Word then stops with "Word found unreadable content".
The caption paragraph also carries two property blocks where the format allows one. Each cell is
closed with a paragraph, the two blocks are merged, and the children of every block are put in the
order the format sets.

Tables. The house layout of 1 January 2027. Arial 8 pt under 11 pt text. A row of one line is
0.7 cm high, a row of two lines 1.1 cm, and each further line adds 0.4 cm, in the header and the
body alike. Three thin rules, above the header, below the header and below the last row. Only the
header is bold. Text is left aligned, and plain numbers are right aligned where they close the
table. Every table is AutoFit, with each column's width measured from the text in its cells and
written to the column grid, because Word lays a table out from its stored grid. A row whose first
cell is italic and whose other cells are empty is a group line, and runs across the table.

Pictures and lines. A picture is described by its caption and keeps no file path. A line that ends
with a break is set left, because Word would spread it across the page. The title page, highlights
and cover letter have no line numbers.

Leftovers. The style file's embedded fonts, its unused pictures and its hidden properties are taken
out, so nothing from another document travels with the file.

A second run over a finished file changes nothing.
"""
import functools
import itertools
import os
import re
import sys
import tempfile
import zipfile
from pathlib import Path

from lxml import etree
from PIL import ImageFont

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
WP = "http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
A = "http://schemas.openxmlformats.org/drawingml/2006/main"
PIC = "http://schemas.openxmlformats.org/drawingml/2006/picture"
REL = "http://schemas.openxmlformats.org/package/2006/relationships"
TYPES = "http://schemas.openxmlformats.org/package/2006/content-types"


def q(tag):
    return f"{{{W}}}{tag}"


CM = 1440 / 2.54                       # twentieths of a point in a centimetre, the unit Word uses
POINTS = 8                             # size of table text
MARGIN = 57                            # 0.1 cm at the left and right of a cell
RULE = "4"                             # eighths of a point, so a rule of half a point
GAP = 0.35 * CM                        # most spare width given to a column of one-line cells
SLACK = 1.02                           # a measured line is taken as 2% wider, for rounding in Word
FONTS = [("/System/Library/Fonts/Supplemental/Arial.ttf",
          "/System/Library/Fonts/Supplemental/Arial Bold.ttf"),
         ("/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",   # Arial's own widths
          "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf")]

ORDER = {
    "pPr": """pStyle keepNext keepLines pageBreakBefore framePr widowControl numPr suppressLineNumbers
        pBdr shd tabs suppressAutoHyphens kinsoku wordWrap overflowPunct topLinePunct autoSpaceDE
        autoSpaceDN bidi adjustRightInd snapToGrid spacing ind contextualSpacing mirrorIndents
        suppressOverlap jc textDirection textAlignment textboxTightWrap outlineLvl divId cnfStyle
        rPr sectPr pPrChange""".split(),
    "rPr": """rStyle rFonts b bCs i iCs caps smallCaps strike dstrike outline shadow emboss imprint
        noProof snapToGrid vanish webHidden color spacing w kern position sz szCs highlight u effect
        bdr shd fitText vertAlign rtl cs em lang eastAsianLayout specVanish oMath""".split(),
    "tcPr": """cnfStyle tcW gridSpan hMerge vMerge tcBorders shd noWrap tcMar textDirection tcFitText
        vAlign hideMark""".split(),
    "tblPr": """tblStyle tblpPr tblOverlap bidiVisual tblStyleRowBandSize tblStyleColBandSize tblW jc
        tblCellSpacing tblInd tblBorders shd tblLayout tblCellMar tblLook tblCaption
        tblDescription""".split(),
}
BLOCKS = {q("p"), q("tbl"), q("sdt")}


# ---- Measuring text

@functools.lru_cache(maxsize=None)
def faces():
    for regular, bold in FONTS:
        if os.path.exists(regular) and os.path.exists(bold):
            return ImageFont.truetype(regular, 400), ImageFont.truetype(bold, 400)
    raise SystemExit("finish-word: no Arial or Liberation Sans on this machine to measure table text with")


@functools.lru_cache(maxsize=None)
def width(text, bold):
    """Width of one line of table text, in twentieths of a point."""
    return faces()[bold].getlength(text) / 400 * POINTS * 20 * SLACK


def line_count(paragraphs, room, bold):
    """Lines that a cell's paragraphs take when their words wrap in the given room."""
    total = 0
    for text in paragraphs:
        n, used = 1, 0.0
        for word in text.split(" "):
            w = width(word, bold)
            if used and used + width(" ", bold) + w > room:
                n, used = n + 1, w
            else:
                used += w + (width(" ", bold) if used else 0)
        total += n
    return total


def paragraphs_of(tc):
    out = []
    for p in tc.findall(q("p")):
        text = "".join(t.text or "" if t.tag == q("t") else "\n" for t in p.iter(q("t"), q("br")))
        out += [re.sub(r"[ \n]+$", "", s) for s in text.split("\n")]
    return out


def text_of(el):
    return "".join(t.text or "" for t in el.iter(q("t"))).strip()


# ---- Small helpers on the markup

def put(parent, tag, order=None, **attributes):
    """Replace or add one child of a property block, leaving the block in the format's order."""
    for old in parent.findall(q(tag)):
        parent.remove(old)
    child = etree.Element(q(tag))
    for name, value in attributes.items():
        child.set(q(name), str(value))
    parent.append(child)
    if order:
        arrange(parent, order)
    return child


def block(el, tag):
    """The property block of an element, made first in it when it is missing."""
    found = el.find(q(tag))
    if found is None:
        found = etree.Element(q(tag))
        el.insert(0, found)
    return found


def arrange(el, order):
    """Put the children of a property block in the format's order, the last of any repeat winning."""
    rank = {q(name): i for i, name in enumerate(order)}
    seen = {}
    for child in list(el):
        if child.tag in rank:
            if child.tag in seen:
                el.remove(seen[child.tag])
            seen[child.tag] = child
    for child in sorted(el, key=lambda c: rank.get(c.tag, 999)):
        el.append(child)


# ---- Repairs

def repair(root):
    for p in root.iter(q("p")):
        first, *extra = p.findall(q("pPr")) or [None]
        for other in extra:
            for child in list(other):
                first.append(child)
            p.remove(other)
        if first is not None and p.index(first):
            p.insert(0, first)
    for tag, order in ORDER.items():
        for el in root.iter(q(tag)):
            arrange(el, order)
    for jc in root.iter(q("jc")):
        if jc.get(q("val")) in ("start", "end"):
            jc.set(q("val"), {"start": "left", "end": "right"}[jc.get(q("val"))])


def close_cells(root):
    """Word needs a paragraph after a table that closes a cell. This one is a point high."""
    for tc in root.iter(q("tc")):
        blocks = [c for c in tc if c.tag in BLOCKS]
        if not blocks or blocks[-1].tag == q("tbl"):
            close_cell(tc, blocks)
        last = [c for c in tc if c.tag in BLOCKS][-1]
        if last.tag == q("p"):         # a marker after the last paragraph goes inside it
            for marker in list(last.itersiblings()):
                last.append(marker)


def close_cell(tc, blocks):
    p = etree.Element(q("p"))
    ppr = etree.SubElement(p, q("pPr"))
    etree.SubElement(ppr, q("suppressLineNumbers"))
    put(ppr, "spacing", before=0, after=0, line=20, lineRule="exact")
    rpr = etree.SubElement(ppr, q("rPr"))
    put(rpr, "sz", val=2)
    put(rpr, "szCs", val=2)
    if blocks:
        blocks[-1].addnext(p)
    else:
        tc.append(p)


# ---- Tables

def cells_of(tr):
    """Each cell of a row as its first column, the columns it spans and the cell."""
    out, at = [], 0
    for tc in tr.findall(q("tc")):
        span = tc.find(f"{q('tcPr')}/{q('gridSpan')}")
        n = int(span.get(q("val"))) if span is not None else 1
        out.append((at, n, tc))
        at += n
    return out


def is_italic(tc):
    runs = [r for r in tc.iter(q("r")) if text_of(r)]
    return bool(runs) and all(
        (i := r.find(f"{q('rPr')}/{q('i')}")) is not None and i.get(q("val"), "true") not in ("false", "0")
        for r in runs)


def is_group_line(tr, ncol):
    cells = cells_of(tr)
    first = cells[0][2]
    return ncol > 1 and is_italic(first) and not any(text_of(tc) for _, _, tc in cells[1:])


NUMBER = re.compile(r"^(< )?[−-]?[\d,]*\.?\d+$")


def column_widths(grid_rows, ncol, room):
    """The column widths, with more lines a cell allowed only where fewer do not fit the page."""
    for deepest in (2, 3, 4, 6, 9, 14, 20, 40):
        widths = try_widths(grid_rows, ncol, room, deepest)
        if widths:
            return widths
        if deepest ** ncol > 300000:
            break
    raise SystemExit("finish-word: a table is too wide for the page even with every cell wrapped")


def try_widths(grid_rows, ncol, room, deepest):
    """The widths that give the lowest table, each measured from the text in the column.

    Every column is tried at the narrowest width that keeps its cells to one, two or more lines.
    Among the sets that fit the page, the one with the fewest rows over two lines is taken, then the
    lowest table, then the narrowest."""
    options = []
    for j in range(ncol):
        own = [(i, paragraphs_of(tc), head) for i, head, cells in grid_rows
               for at, n, tc in cells if at == j and n == 1]
        floor = max((width(w, h) for _, ps, h in own for s in ps for w in s.split(" ")), default=0)
        full = max((width(s, h) for _, ps, h in own for s in ps), default=0)
        tried = {}
        for limit in range(1, deepest + 1):
            lo, hi = floor, full
            if max((line_count(ps, lo, h) for _, ps, h in own), default=1) <= limit:
                hi = lo
            while hi - lo > 5:
                mid = (lo + hi) / 2
                if max(line_count(ps, mid, h) for _, ps, h in own) <= limit:
                    hi = mid
                else:
                    lo = mid
            hi = hi + 1
            tried.setdefault(round(hi), {i: line_count(ps, hi, h) for i, ps, h in own})
        options.append([(w + 2 * MARGIN, n) for w, n in tried.items()])
    wide = [(i, at, n, paragraphs_of(tc), head) for i, head, cells in grid_rows
            for at, n, tc in cells if n > 1 and text_of(tc)]
    best = None
    for combo in itertools.product(*options):
        widths = [w for w, _ in combo]
        if sum(widths) > room:
            continue
        depth = {}
        for _, counts in combo:
            for i, n in counts.items():
                depth[i] = max(depth.get(i, 1), n)
        for i, at, n, ps, head in wide:
            depth[i] = max(depth.get(i, 1), line_count(ps, sum(widths[at:at + n]) - 2 * MARGIN, head))
        key = (sum(n > 2 for n in depth.values()), sum(row_height(n) for n in depth.values()), sum(widths))
        if best is None or key < best[0]:
            best = (key, widths)
    if best is None:
        return None
    widths = best[1]
    spare = room - sum(widths)
    wrapped = [j for j in range(ncol) if widths[j] < options[j][0][0] - 1]
    if wrapped:                        # long columns take what is left of the page
        share = sum(widths[j] for j in wrapped)
        widths = [w + spare * w / share if j in wrapped else w for j, w in enumerate(widths)]
    else:                              # a table of one-line cells is not stretched across the page
        widths = [w + min(GAP, spare / ncol) for w in widths]
    return [int(w) for w in widths]


def row_height(n):
    return round((0.7 if n <= 1 else 1.1 + 0.4 * (n - 2)) * CM)


def set_cell(tc, head, jc, above, below, keep):
    tcpr = block(tc, "tcPr")
    for tag in ("tcBorders", "shd", "tcMar", "noWrap"):
        for old in tcpr.findall(q(tag)):
            tcpr.remove(old)
    borders = etree.SubElement(tcpr, q("tcBorders"))
    for side, drawn in (("top", above), ("left", False), ("bottom", below), ("right", False)):
        e = etree.SubElement(borders, q(side))
        for name, value in (("val", "single" if drawn else "nil"), ("sz", RULE if drawn else "0"),
                            ("space", "0"), ("color", "000000" if drawn else "auto")):
            e.set(q(name), value)
    put(tcpr, "vAlign", ORDER["tcPr"], val="center")
    for p in tc.findall(q("p")):
        ppr = block(p, "pPr")
        for tag in ("pBdr", "ind", "shd", "keepNext"):
            for old in ppr.findall(q(tag)):
                ppr.remove(old)
        put(ppr, "spacing", before=0, after=0, line=240, lineRule="auto")
        put(ppr, "jc", val=jc)
        if keep:
            put(ppr, "keepNext")
        if ppr.find(q("rPr")) is None:
            etree.SubElement(ppr, q("rPr"))
        for holder in [ppr] + list(p.iter(q("r"))):
            rpr = block(holder, "rPr") if holder is not ppr else ppr.find(q("rPr"))
            for tag in ("b", "bCs", "u", "strike", "color"):
                for old in rpr.findall(q(tag)):
                    rpr.remove(old)
            put(rpr, "rFonts", ascii="Arial", hAnsi="Arial", eastAsia="Arial", cs="Arial")
            put(rpr, "b", val="true" if head else "false")
            put(rpr, "bCs", val="true" if head else "false")
            put(rpr, "sz", val=2 * POINTS)
            put(rpr, "szCs", val=2 * POINTS)
            arrange(rpr, ORDER["rPr"])
        arrange(ppr, ORDER["pPr"])


def set_table(tbl, room, nested):
    rows = tbl.findall(q("tr"))
    ncol = max(at + n for tr in rows for at, n, _ in cells_of(tr))
    heads = [i for i, tr in enumerate(rows) if tr.find(f"{q('trPr')}/{q('tblHeader')}") is not None] or [0]
    groups = {i for i, tr in enumerate(rows) if i not in heads and is_group_line(tr, ncol)}
    for i in groups:                   # a group line runs across the table
        cells = cells_of(rows[i])
        put(block(cells[0][2], "tcPr"), "gridSpan", ORDER["tcPr"], val=ncol)
        for _, _, tc in cells[1:]:
            rows[i].remove(tc)
    body = [i for i in range(len(rows)) if i not in heads]
    plain = []
    for j in range(ncol):
        values = [text_of(tc) for i in body if i not in groups for at, n, tc in cells_of(rows[i]) if at == j]
        plain.append(any(values) and all(NUMBER.match(v) for v in values if v))
    closing = ncol
    while closing > 0 and plain[closing - 1]:
        closing -= 1
    right = set(range(closing, ncol)) if not any(plain[:closing]) else set()

    grid_rows = [(i, i in heads, cells_of(tr)) for i, tr in enumerate(rows) if i not in groups]
    widths = column_widths(grid_rows, ncol, room)

    tblpr = block(tbl, "tblPr")
    for tag in ("tblBorders", "tblInd", "jc", "shd", "tblpPr"):
        for old in tblpr.findall(q(tag)):
            tblpr.remove(old)
    put(tblpr, "tblW", w=sum(widths), type="dxa")
    put(tblpr, "jc", val="left")
    put(tblpr, "tblInd", w=0, type="dxa")
    put(tblpr, "tblLayout", type="autofit")
    margins = put(tblpr, "tblCellMar")
    for side, w in (("top", 0), ("left", MARGIN), ("bottom", 0), ("right", MARGIN)):
        e = etree.SubElement(margins, q(side))
        e.set(q("w"), str(w))
        e.set(q("type"), "dxa")
    put(tblpr, "tblLook", firstRow="1", lastRow="0", firstColumn="0", lastColumn="0", noHBand="1", noVBand="1",
        val="0620")
    arrange(tblpr, ORDER["tblPr"])
    for old in tbl.findall(q("tblGrid")):
        tbl.remove(old)
    grid = etree.Element(q("tblGrid"))
    for w in widths:
        etree.SubElement(grid, q("gridCol")).set(q("w"), str(w))
    tblpr.addnext(grid)

    depth = []
    for i, tr in enumerate(rows):
        n = 1
        for at, span, tc in cells_of(tr):
            space = sum(widths[at:at + span]) - 2 * MARGIN
            n = max(n, line_count(paragraphs_of(tc), space, i in heads))
        depth.append(n)
    low = sum(row_height(n) for n in depth) < 20 * CM
    starts = {i for i in body if text_of(cells_of(rows[i])[0][2])}
    for i, tr in enumerate(rows):
        trpr = block(tr, "trPr")
        for tag in ("trHeight", "jc", "cantSplit", "tblHeader"):
            for old in trpr.findall(q(tag)):
                trpr.remove(old)
        etree.SubElement(trpr, q("cantSplit"))
        put(trpr, "trHeight", val=row_height(depth[i]), hRule="atLeast")
        if i in heads:
            etree.SubElement(trpr, q("tblHeader"))
        last = i == len(rows) - 1
        # A table outside a float stays on one page when it is short, and breaks between groups when it is long.
        keep = not nested and not last and (low or i in heads or i + 1 not in starts or i in groups)
        for at, span, tc in cells_of(tr):
            put(block(tc, "tcPr"), "tcW", ORDER["tcPr"], w=sum(widths[at:at + span]), type="dxa")
            set_cell(tc, i in heads, "right" if at in right and span == 1 else "left",
                     above=i == heads[0], below=i == heads[-1] or last, keep=keep)
    return depth, widths


CAPTION = re.compile(r"^(Table|Figure)[\s\xa0]+S?\d+[.:]")


def set_caption(p):
    """A caption is left aligned, and a table's caption stands a little above its top rule."""
    ppr = block(p, "pPr")
    put(ppr, "jc", val="left")
    if text_of(p).startswith("Table"):
        spacing = ppr.find(q("spacing"))
        if spacing is None:
            spacing = etree.SubElement(ppr, q("spacing"))
        spacing.set(q("after"), "80")
    arrange(ppr, ORDER["pPr"])


def set_float(outer, page):
    """Quarto's one-cell table round a float, set to the text width with no margins of its own."""
    tblpr = block(outer, "tblPr")
    put(tblpr, "tblW", w=page, type="dxa")
    put(tblpr, "tblInd", w=0, type="dxa")
    margins = put(tblpr, "tblCellMar")
    for side in ("top", "left", "bottom", "right"):
        e = etree.SubElement(margins, q(side))
        e.set(q("w"), "0")
        e.set(q("type"), "dxa")
    arrange(tblpr, ORDER["tblPr"])
    grid = outer.find(q("tblGrid"))
    for col in grid.findall(q("gridCol")):
        col.set(q("w"), str(page))
    for tr in outer.findall(q("tr")):  # a float stays on one page
        trpr = block(tr, "trPr")
        if trpr.find(q("cantSplit")) is None:
            etree.SubElement(trpr, q("cantSplit"))
        for tc in tr.findall(q("tc")):
            put(block(tc, "tcPr"), "tcW", ORDER["tcPr"], w=page, type="dxa")
            for p in tc.findall(q("p")):
                if CAPTION.match(text_of(p)):
                    set_caption(p)


def set_pictures(root, page):
    limit = int(page * 635)            # twentieths of a point to the drawing unit
    for inline in root.iter(f"{{{WP}}}inline", f"{{{WP}}}anchor"):
        extents = [inline.find(f"{{{WP}}}extent")] + [
            e for x in inline.iter(f"{{{A}}}xfrm") for e in x.findall(f"{{{A}}}ext")]
        cx = int(extents[0].get("cx"))
        if cx > limit:
            for e in extents:
                e.set("cx", str(round(int(e.get("cx")) * limit / cx)))
                e.set("cy", str(round(int(e.get("cy")) * limit / cx)))


def name_pictures(root):
    """Each picture is described by its own caption, and no file path stays with it."""
    for inline in root.iter(f"{{{WP}}}inline", f"{{{WP}}}anchor"):
        for el in inline.iter(f"{{{PIC}}}cNvPr"):
            el.set("descr", "")
        shown = inline.find(f"{{{WP}}}docPr")
        p = next(inline.iterancestors(q("p")), None)
        if shown is None or shown.get("descr") or p is None:
            continue
        for other in p.itersiblings(q("p")):
            if CAPTION.match(text_of(other)):
                shown.set("descr", re.sub(r"\s+", " ", text_of(other)))
                break


# ---- Running text

def unstretch(root):
    """Word spreads a justified line that ends with a break across the page, so it is set left."""
    for p in root.iter(q("p")):
        ppr = p.find(q("pPr"))
        broken = any(br.get(q("type")) in (None, "textWrapping") for br in p.iter(q("br")))
        if broken and (ppr is None or ppr.find(q("jc")) is None):
            put(block(p, "pPr"), "jc", ORDER["pPr"], val="left")


def set_plain(root, name):
    """The title page, highlights and cover letter have no line numbers. The first two are left
    aligned in text of the body size, and the letter's lines are set closer, to fit one page."""
    for sect in root.iter(q("sectPr")):
        for el in sect.findall(q("lnNumType")):
            sect.remove(el)
    for p in root.iter(q("p")):
        ppr = block(p, "pPr")
        if name.startswith("cover-letter"):
            put(ppr, "spacing", ORDER["pPr"], before=140, after=140, line=264, lineRule="auto")
            continue
        style = ppr.find(q("pStyle"))
        if style is not None and style.get(q("val")) == "Compact":
            style.set(q("val"), "BodyText")
        put(ppr, "jc", ORDER["pPr"], val="left")


# ---- Leftovers of the style file

def clean_package(parts):
    """Drop embedded fonts, pictures no part uses, and the hidden properties of the style file."""
    drop = {n for n in parts if n.endswith("/") or n.startswith(("word/fonts/", "customXml/"))
            or n in ("docProps/custom.xml", "word/_rels/fontTable.xml.rels")}
    for rels in [n for n in parts if n.endswith(".rels") and n not in drop]:
        folder = Path(rels).parent.parent
        source = str(folder / Path(rels).name[:-5])
        tree = etree.fromstring(parts[rels])
        used = parts.get(source, b"").decode("utf8", "ignore")
        for r in list(tree):
            if r.get("TargetMode") == "External":
                continue
            target = os.path.normpath(str(folder / r.get("Target"))) if not r.get("Target").startswith("/") \
                else r.get("Target")[1:]
            picture = "/media/" in target
            if picture and f'"{r.get("Id")}"' not in used:
                drop.add(target)
            if target in drop:
                tree.remove(r)
        parts[rels] = etree.tostring(tree, xml_declaration=True, encoding="UTF-8", standalone=True)
    types = etree.fromstring(parts["[Content_Types].xml"])
    for el in types.findall(f"{{{TYPES}}}Override"):
        if el.get("PartName")[1:] in drop:
            types.remove(el)
    parts["[Content_Types].xml"] = etree.tostring(types, xml_declaration=True, encoding="UTF-8", standalone=True)
    for name, tags in (("word/fontTable.xml", ("embedRegular", "embedBold", "embedItalic", "embedBoldItalic")),
                       ("word/settings.xml", ("embedTrueTypeFonts", "embedSystemFonts", "saveSubsetFonts",
                                              "rsids", "docVars", "attachedTemplate"))):
        if name in parts:
            tree = etree.fromstring(parts[name])
            for el in [e for e in tree.iter() if e.tag in {q(t) for t in tags}]:
                el.getparent().remove(el)
            parts[name] = etree.tostring(tree, xml_declaration=True, encoding="UTF-8", standalone=True)
    if "docProps/app.xml" in parts:    # the page and word counts there were the style file's own
        parts["docProps/app.xml"] = (
            b'<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n<Properties xmlns="http://schemas.'
            b'openxmlformats.org/officeDocument/2006/extended-properties"></Properties>')
    return {n: data for n, data in parts.items() if n not in drop}


# ---- One file

def finish(path):
    path = Path(path)
    with zipfile.ZipFile(path) as z:
        parts = {n: z.read(n) for n in z.namelist()}
    root = etree.fromstring(parts["word/document.xml"])
    body = root.find(q("body"))
    repair(root)
    size, mar = body.find(f"{q('sectPr')}/{q('pgSz')}"), body.find(f"{q('sectPr')}/{q('pgMar')}")
    page = 9360                        # US Letter inside margins of one inch, where the file names no page
    if size is not None and mar is not None:
        page = int(size.get(q("w"))) - int(mar.get(q("left"))) - int(mar.get(q("right")))
    report = []
    for tbl in list(root.iter(q("tbl"))):
        inner = tbl.find(f".//{q('tbl')}") is not None
        single = len(tbl.findall(f".//{q('tc')}")) == 1
        if inner or (single and any(CAPTION.match(text_of(p)) for p in tbl.iter(q("p")))):
            set_float(tbl, page)
            continue
        if single or tbl.find(f".//{q('drawing')}") is not None:
            continue
        nested = next(tbl.iterancestors(q("tbl")), None) is not None
        depth, widths = set_table(tbl, page, nested)
        before = tbl.getprevious()
        while before is not None and before.tag != q("p"):
            before = before.getprevious()
        name = text_of(before)[:9] if before is not None and CAPTION.match(text_of(before)) else "a table"
        if not nested and before is not None and CAPTION.match(text_of(before)):
            ppr = block(before, "pPr")  # the supplement's captions, set like the manuscript's
            put(ppr, "pStyle", val="ImageCaption")
            put(ppr, "keepNext")
            put(ppr, "spacing", before=200)
            set_caption(before)
        report.append(f"{name} {sum(widths) / CM:.1f} cm wide, rows of {min(depth)} to {max(depth)} lines")
    close_cells(root)
    set_pictures(root, page)
    name_pictures(root)
    unstretch(root)
    if path.name.lower().startswith(("title-page", "highlights", "cover-letter")):
        set_plain(root, path.name.lower())
    parts["word/document.xml"] = etree.tostring(root, xml_declaration=True, encoding="UTF-8", standalone=True)
    parts = clean_package(parts)
    handle, temporary = tempfile.mkstemp(suffix=".docx", dir=path.parent)
    os.close(handle)
    with zipfile.ZipFile(temporary, "w", zipfile.ZIP_DEFLATED) as z:
        for name in ["[Content_Types].xml"] + [n for n in parts if n != "[Content_Types].xml"]:
            z.writestr(name, parts[name])
    os.chmod(temporary, 0o644)
    os.replace(temporary, path)
    print(f"finish-word: {path.name} finished" + "".join(f"\n  {line}" for line in report))


def targets():
    if len(sys.argv) > 1:
        return sys.argv[1:]
    written = [Path(p) for p in os.environ.get("QUARTO_PROJECT_OUTPUT_FILES", "").split("\n") if p]
    files = [p for p in written if p.suffix == ".docx"]
    for p in written:                  # a render of the manuscript also builds these two
        if p.stem == "manuscript":
            files += [p.with_name(n) for n in ("supplementary-material.docx", "highlights.docx")]
    return [p for p in dict.fromkeys(files) if p.exists()]


if __name__ == "__main__":
    for file in targets():
        finish(file)
