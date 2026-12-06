#!/usr/bin/env python3
"""Convert raw chapter saves references/chapterN (Gullo & Dixon) into Markdown with front matter,
then move the raw file to references/_raw/. Usage: python3 -I tools/ingest_gullo.py"""
import re, sys, pathlib, shutil
sys.path.insert(0, str(pathlib.Path(__file__).parent))
import html2md
R = pathlib.Path("references"); D = R / "gullo-dixon-2021-design-for-maintainability"; D.mkdir(exist_ok=True)
for raw in sorted(R.glob("chapter*")):
    if not raw.is_file(): continue
    md = html2md.convert(raw.read_text(encoding="utf-8"))
    md = re.sub(r"([a-z.])and ([A-Z])", r"\1 and \2", md, count=1)  # author line glue from the reader
    lines = md.splitlines()
    m = re.match(r"# (?:Appendix )?(\w+) (.+)", lines[0])
    if not m: print(f"SKIP {raw.name}: no chapter heading"); continue
    num, title = m.group(1), m.group(2)
    authors = lines[2].strip("* ") if len(lines) > 2 and lines[2].startswith("*") else "Gullo, Dixon (eds.)"
    slug = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-")[:40].rstrip("-")
    out = D / (f"ch{int(num):02d}-{slug}.md" if num.isdigit() else f"app{num}-{slug}.md")
    out.write_text(f"""---
source: L. J. Gullo, J. Dixon (eds.), Design for Maintainability, Wiley, 2021 (ISBN 978-1-119-57851-2)
chapter: "{num} — {title} ({authors})"
captured: 2026-12-06, from the author's Perlego reader session, converted with tools/html2md.py
use: Context for writing. Cite, do not copy. Short quotes only, with page/section reference.
---

""" + md, encoding="utf-8")
    shutil.move(str(raw), str(R / "_raw" / raw.name))
    print(f"{out.name}\t{len(md.split())} words\t{sum(l.startswith('|') for l in lines)} table lines")
