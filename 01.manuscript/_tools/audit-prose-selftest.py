"""Proof that every check of audit-prose.py can fail. Each fault is planted in a fresh copy of the
Word file and the highlights, and the check must then fail and name the planted text.

Usage, from 01.manuscript/:
    python3 _tools/audit-prose-selftest.py Manuscript-YYYYMMDD.docx highlights.md SCRATCH_DIR

The copies are made under SCRATCH_DIR, and the manuscript itself is never written.
"""
import re
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
docx, hl, scratch = (Path(x).resolve() for x in sys.argv[1:4])


def fresh(name):
    d = scratch / name
    if d.exists():
        shutil.rmtree(d)
    d.mkdir(parents=True)
    shutil.copy2(docx, d / "ms.docx")
    shutil.copy2(hl, d / "hl.md")
    return d


def edit_xml(path, fn):
    tmp = path.with_suffix(".tmp")
    with zipfile.ZipFile(path) as zin, zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "word/document.xml":
                data = fn(data.decode("utf8")).encode("utf8")
            zout.writestr(item, data)
    tmp.replace(path)


def add_par(path, heading, text):
    """Insert a body paragraph straight after the first heading whose text starts with heading."""
    par = (f'<w:p><w:pPr><w:pStyle w:val="BodyText"/></w:pPr><w:r><w:t xml:space="preserve">{text}'
           f'</w:t></w:r></w:p>')

    def fn(x):
        m = re.search(r'<w:p\b(?:(?!</w:p>).)*?w:val="Heading\d"(?:(?!</w:p>).)*?<w:t[^>]*>'
                      + re.escape(heading) + r'.*?</w:p>', x, re.S)
        assert m, f"heading {heading!r} not found"
        return x[:m.end()] + par + x[m.end():]
    edit_xml(path, fn)


def audit(d):
    out = subprocess.run([sys.executable, str(HERE / "audit-prose.py"), str(d / "ms.docx"),
                          "--highlights", str(d / "hl.md"), "--list"], capture_output=True, text=True).stdout
    blocks, cur = {}, None
    for line in out.splitlines():
        m = re.match(r"(PASS|FAIL)\s+(\d) ", line)
        if m:
            cur = m.group(2)
            blocks[cur] = [m.group(1), ""]
        elif cur and line.startswith("      "):
            blocks[cur][1] += line + "\n"
    return blocks


def plant_1(d):
    s = "Planted long sentence " + "with many words " * 12 + "ended here."
    add_par(d / "ms.docx", "3.1", s)
    return ["Planted long sentence"]


def plant_2(d):
    add_par(d / "ms.docx", "3.1", "Planted dash sentence \u2014 with an aside.")
    return ["em-dash: Planted dash sentence"]


def plant_3(d):
    add_par(d / "ms.docx", "3.1", "But planted opener sentence was here.")
    return ["But planted opener"]


def plant_4(d):
    add_par(d / "ms.docx", "3.1", "The planted index is high in summer.")
    return ["is: The planted index"]


def plant_5(d):
    add_par(d / "ms.docx", "3.1", "Planted counts above fixed cutoffs were shown.")
    return ["fixed cutoffs: Planted counts"]


def plant_6(d):
    for h in ("1. Introduction", "2.1", "3.1"):
        add_par(d / "ms.docx", h, "A planted value of 98.76 days was printed.")
    return ["98.76 printed in 3 sections"]


def plant_7(d):
    def fn(x):
        m = re.search(r'w:val="Abstract"/>.*?(</w:p>)', x, re.S)
        assert m, "abstract not found"
        run = '<w:r><w:t xml:space="preserve"> Planted words one two three four five six seven.</w:t></w:r>'
        return x[:m.start(1)] + run + x[m.start(1):]
    edit_xml(d / "ms.docx", fn)
    (d / "hl.md").write_text((d / "hl.md").read_text(encoding="utf8")
                             + "- Planted highlight " + "far too long " * 6 + "\n", encoding="utf8")
    return ["words, over 250", "characters, over 85: Planted highlight"]


base = audit(fresh("clean"))
print("clean copy:", ", ".join(f"{k} {v[0]}" for k, v in sorted(base.items())))
plants = [plant_1, plant_2, plant_3, plant_4, plant_5, plant_6, plant_7]
proved = 0
for n, plant in enumerate(plants, start=1):
    d = fresh(f"plant-{n}")
    markers = plant(d)
    got = audit(d).get(str(n), ["MISSING", ""])
    named = all(mk in got[1] for mk in markers)
    ok = got[0] == "FAIL" and named
    proved += ok
    state = "passed clean, failed planted" if base[str(n)][0] == "PASS" else "already failing clean, planted fault named"
    print(f"check {n}: {'proved' if ok else 'NOT PROVED'}" + (f", {state}" if ok else ""))
    if not ok:
        print(got[1] or "      (no detail)")
print(f"{proved} of {len(plants)} checks proved able to fail")
sys.exit(0 if proved == len(plants) else 1)
