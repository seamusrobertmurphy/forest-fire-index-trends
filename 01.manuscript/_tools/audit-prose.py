"""Prose audit of a rendered Word manuscript, for the redraft planned on 2026-12-16 (task 3).

Usage, from 01.manuscript/:
    python3 _tools/audit-prose.py Manuscript-YYYYMMDD.docx [--highlights highlights.md] [--list]

It reads the abstract and the five numbered sections, skipping headings, captions, tables and
references, and exits with status 1 if any of seven checks fails.
  1. A sentence runs over 30 words, citation brackets and verbatim quotations not counted, since a
     quotation is the one exception to the ceiling.
  2. Banned punctuation in prose, an em-dash, an en-dash outside a numeric range, a colon outside
     notation, a double hyphen or the section sign.
  3. A sentence opens with So, And, But or Because.
  4. A present-tense auxiliary (is, are, has, have, does, do) outside a quotation.
  5. A glossary term, in the prose or the highlights, other than the one Seamus chose, "fixed" for thresholds in index units
     where he chose "absolute" on 2026-12-18, and "migration" where the charter says "net".
  6. A decimal number is printed in three or more of the five sections.
  7. The abstract runs over 250 words, or the highlights are not 3 to 5 bullets of at most 85
     characters.
With --list, every failing sentence is printed in full, not only the first five of each check.
"""
import argparse
import re
import sys
import zipfile
from pathlib import Path

from lxml import etree

W = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
w = lambda tag: f"{{{W}}}{tag}"
# A word is a space-delimited token holding a letter or digit, so "13:00" and "6,840" are one word each
WORD = re.compile(r"[^\s]*[A-Za-z0-9À-ɏ][^\s]*")
BODY = ["Introduction", "Methods", "Results", "Discussion", "Conclusions"]
LIMIT, ABSTRACT_LIMIT, HL_CHARS = 30, 250, 85
# A bracket holding a year, or n.d., is an author-year citation; a bracket opening with p. or pp. is a page citation
CITE = re.compile(r"\((?=[^()]*(?:\b(?:1[89]|20)\d{2}[a-z]?\b|n\.d\.))[^()]*\)|\[\s*pp?\.[^\]]*\]")
ABBREV = re.compile(r"\b(et al|e\.g|i\.e|pp?|Figs?|vs|cf|No|ca|approx|[A-Z])\.")
SPLIT = re.compile(r"(?<=[.!?])[”\"]?\s+(?=[A-Z0-9“\"(\[−-])")
QUOTE = re.compile(r"“[^”]*”|\"[^\"]*\"")
PRESENT = re.compile(r"\b(is|are|has|have|does|do|isn’t|aren’t|doesn’t)\b", re.I)
# "have" after a modal within three words is a past form, as in "would therefore have overstated";
# ", that is" glosses a term, as in "not overwintered, that is carried over"
MODAL = re.compile(r"\b(would|could|might|may|must|should|will|need not|to)\s+(?:\w+\s+){0,2}$", re.I)
OPENERS = re.compile(r"^(So|And|But|Because)\b")
# Thresholds in index units are "absolute" (Seamus, 2026-12-18); the S1 to S3 contrast is "net" (charter, 2026-12-18)
GLOSSARY = re.compile(r"\bfixed(?:\s+\w+){0,2}?\s+(thresholds?|values?|class(?:es)?|breakpoints?|cut-?offs?)\b"
                      r"|\bmigration\b", re.I)
DECIMAL = re.compile(r"(?<![\d.,])\d+\.\d+(?![\d])")
SKIP_STYLES = ("Title", "Subtitle", "Author", "Date", "AbstractTitle", "SourceCode", "Bibliography")


def read(docx):
    """Abstract text and the paragraphs of each numbered section, captions and tables left out."""
    root = etree.fromstring(zipfile.ZipFile(docx).read("word/document.xml"))
    abstract, sec, h1 = [], {}, None
    for child in root.find(w("body")):
        if child.tag != w("p"):
            continue
        s = child.find(f"{w('pPr')}/{w('pStyle')}")
        st = s.get(w("val")) if s is not None else ""
        t = "".join(n.text or "" for n in child.iter(w("t"))).strip()
        if st == "Heading1":
            h1 = re.sub(r"^[\d.]+\s*", "", t)
            continue
        if st.startswith("Heading") or st in SKIP_STYLES or "aption" in st or not t:
            continue
        if st == "Abstract":
            abstract.append(t)
        elif h1 in BODY:
            sec.setdefault(h1, []).append(t)
    return abstract, sec


def sentences(par):
    """A paragraph split into sentences, with each sentence's text after citation brackets are removed."""
    protected = ABBREV.sub(lambda m: m.group(1) + "\u2024", par)
    out = []
    for s in SPLIT.split(protected):
        s = s.replace("\u2024", ".").strip()
        if s:
            out.append((s, re.sub(r"\s+", " ", CITE.sub("", s)).strip()))
    return out


def all_sentences(abstract, sec):
    for name, pars in [("Abstract", abstract)] + [(k, sec.get(k, [])) for k in BODY]:
        for p in pars:
            if p.startswith("Keywords"):
                continue
            for s, bare in sentences(p):
                yield name, s, bare


def check_length(items):
    bad = []
    for n, s, b in items:
        k = len(WORD.findall(QUOTE.sub("", b)))
        if k > LIMIT:
            bad.append((n, f"{k} words outside quotations: {s}"))
    return bad, f"{len(items)} sentences"


def check_punctuation(items):
    bad = []
    for n, s, b in items:
        prose = QUOTE.sub("", b)
        found = []
        if "—" in prose:
            found.append("em-dash")
        if re.search(r"(?<!\d)–|–(?!\d)", prose):
            found.append("en-dash outside a range")
        if re.search(r"(?<!\d):(?!\d)", re.sub(r"\bEPSG:\d+", "", prose)):
            found.append("colon")
        if "--" in prose:
            found.append("double hyphen")
        if "§" in prose:
            found.append("section sign")
        if found:
            bad.append((n, f"{', '.join(found)}: {s}"))
    return bad, ""


def check_openers(items):
    return [(n, s) for n, s, b in items if OPENERS.match(b)], ""


def check_tense(items):
    bad = []
    for n, s, b in items:
        prose = QUOTE.sub("", b)
        hits = sorted({m.group(1).lower() for m in PRESENT.finditer(prose)
                       if not (m.group(1).lower() == "have" and MODAL.search(prose[:m.start()]))
                       and not (m.group(1).lower() == "is" and re.search(r",\s*that\s+$", prose[:m.start()]))})
        if hits:
            bad.append((n, f"{'/'.join(hits)}: {s}"))
    return bad, ""


def check_glossary(items):
    bad = []
    for n, s, b in items:
        hits = [m.group(0) for m in GLOSSARY.finditer(QUOTE.sub("", b))]
        if hits:
            bad.append((n, f"{'; '.join(hits)}: {s}"))
    return bad, "absolute for index-unit thresholds, net for S1 against S3"


def check_repeats(sec):
    where = {}
    for k in BODY:
        text = " ".join(QUOTE.sub("", CITE.sub("", p)) for p in sec.get(k, []))
        for d in set(DECIMAL.findall(text)):
            where.setdefault(d, []).append(k)
    bad = [("Body", f"{d} printed in {len(v)} sections, {', '.join(v)}")
           for d, v in sorted(where.items(), key=lambda x: (-len(x[1]), float(x[0]))) if len(v) >= 3]
    return bad, f"{len(where)} distinct decimals"


def check_limits(abstract, highlights):
    bad = []
    n = len(WORD.findall(" ".join(abstract)))
    if n > ABSTRACT_LIMIT:
        bad.append(("Abstract", f"{n} words, over {ABSTRACT_LIMIT}"))
    note = f"abstract {n} words"
    if highlights:
        bullets = [l[2:].strip() for l in Path(highlights).read_text(encoding="utf8").splitlines() if l.startswith("- ")]
        if not 3 <= len(bullets) <= 5:
            bad.append(("Highlights", f"{len(bullets)} bullets, not 3 to 5"))
        for b in bullets:
            if len(b) > HL_CHARS:
                bad.append(("Highlights", f"{len(b)} characters, over {HL_CHARS}: {b}"))
        note += f", {len(bullets)} highlights of {min(map(len, bullets))} to {max(map(len, bullets))} characters"
    return bad, note


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("docx")
    ap.add_argument("--highlights")
    ap.add_argument("--list", action="store_true")
    a = ap.parse_args()
    abstract, sec = read(a.docx)
    items = list(all_sentences(abstract, sec))
    hl_items = [("Highlights", l[2:].strip(), l[2:].strip()) for l in
                (Path(a.highlights).read_text(encoding="utf8").splitlines() if a.highlights else []) if l.startswith("- ")]
    checks = [
        ("1 sentence length", lambda: check_length(items)),
        ("2 banned punctuation", lambda: check_punctuation(items)),
        ("3 sentence openers", lambda: check_openers(items)),
        ("4 present tense", lambda: check_tense(items)),
        ("5 glossary terms", lambda: check_glossary(items + hl_items)),
        ("6 repeated numbers", lambda: check_repeats(sec)),
        ("7 abstract and highlights", lambda: check_limits(abstract, a.highlights)),
    ]
    failed = 0
    for name, run in checks:
        try:
            bad, note = run()
        except Exception as e:  # a check that cannot run counts as failed
            bad, note = [("", f"check could not run: {type(e).__name__}: {e}")], ""
        by = {}
        for sname, _ in bad:
            by[sname] = by.get(sname, 0) + 1
        counts = ", ".join(f"{k} {v}" for k, v in by.items())
        print(f"{'FAIL' if bad else 'PASS'}  {name}" + (f"  ({note})" if note else "")
              + (f"  [{len(bad)}: {counts}]" if bad else ""))
        for sname, msg in (bad if a.list else bad[:5]):
            print(f"      {sname}. {msg}")
        if bad and not a.list and len(bad) > 5:
            print(f"      and {len(bad) - 5} more")
        failed += bool(bad)
    print(f"{failed} of {len(checks)} checks failed" if failed else f"all {len(checks)} checks passed")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
