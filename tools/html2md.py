#!/usr/bin/env python3
"""Strip a saved (e-reader / web) HTML page down to clean Markdown.

Usage: python3 -I tools/html2md.py <input.html> [output.md]
Default output: <input> with .md extension, next to the input.
Keeps headings, paragraphs, lists, tables, figure captions, bold/italic.
Drops inline styles, scripts, page-break markers and data attributes.
"""
import re, sys, pathlib
from bs4 import BeautifulSoup, NavigableString, Comment, Doctype

BLOCK = {"div","section","header","footer","article","aside","figure","figcaption",
         "p","blockquote","nav","main","body","html"}
DROP = {"script","style","noscript","svg","button","nav","img"}

def skip(c):
    return isinstance(c, Comment) or c.name in DROP or c.get("epub:type") == "pagebreak" \
        or c.get("role") == "doc-pagebreak" or c.get("aria-hidden") == "true"

def fmt(c):
    """Markdown for one inline tag."""
    if c.name == "br": return "  \n"
    t = inline(c)
    if not t.strip(): return t
    lead, core, trail = re.match(r"^(\s*)(.*?)(\s*)$", t, re.S).groups()
    if c.name in ("b","strong"): return f"{lead}**{core}**{trail}"
    if c.name in ("i","em","cite"): return f"{lead}*{core}*{trail}"
    if c.name == "sup": return f"^{core}^"
    return t

def inline(node):
    out = []
    for c in node.children:
        if isinstance(c, NavigableString) and not isinstance(c, Comment):
            out.append(re.sub(r"\s+", " ", str(c)))
        elif not isinstance(c, NavigableString) and not skip(c):
            out.append(fmt(c))
    return "".join(out)

def table(t):
    rows = [[inline(c).strip().replace("|", "\\|") for c in tr.find_all(["th","td"])] for tr in t.find_all("tr")]
    rows = [r for r in rows if any(r)]
    if not rows: return ""
    n = max(map(len, rows)); rows = [r + [""]*(n-len(r)) for r in rows]
    lines = ["| " + " | ".join(rows[0]) + " |", "|" + "---|"*n]
    lines += ["| " + " | ".join(r) + " |" for r in rows[1:]]
    return "\n".join(lines)

def blocks(node, out, depth=0):
    buf = []
    def flush():
        txt = "".join(buf).strip()
        if txt: out.append(txt)
        buf.clear()
    for c in node.children:
        if isinstance(c, (Comment, Doctype)): continue
        if isinstance(c, NavigableString): buf.append(re.sub(r"\s+", " ", str(c))); continue
        if skip(c): continue
        if re.fullmatch(r"h[1-6]", c.name or ""):
            flush(); out.append("#"*int(c.name[1]) + " " + re.sub(r"\s+", " ", inline(c)).strip())
        elif c.name in ("ul","ol"):
            flush(); items = []
            for i, li in enumerate(c.find_all("li", recursive=False), 1):
                mark = f"{i}." if c.name == "ol" else "-"
                if li.find(["figure", "table", "ul", "ol"]):
                    # list item holding block content: render its blocks, mark the first one
                    sub = []; blocks(li, sub, depth + 1)
                    if items: out.append("\n".join(items)); items = []
                    if sub:
                        sub[0] = "  "*depth + f"{mark} " + re.sub(r"^\*\*\d+\*\*\s*", "", sub[0])
                        out.extend(sub)
                    continue
                items.append("  "*depth + f"{mark} " + re.sub(r"^\*\*\d+\*\*\s*", "", inline(li).strip()))
            if items: out.append("\n".join(items))
        elif c.name == "table":
            flush(); out.append(table(c))
        elif c.name == "figcaption":
            flush(); out.append("*" + inline(c).strip() + "*")
        elif c.name in BLOCK or c.find(list(BLOCK) + ["h1","h2","h3","h4","h5","h6","table","ul","ol"]):
            flush(); blocks(c, out, depth)
        else:
            buf.append(fmt(c))
    flush()

def convert(src):
    soup = BeautifulSoup(src, "html.parser")
    out = []; blocks(soup, out)
    md = "\n\n".join(out)
    md = re.sub(r"[ \t]+\n", "\n", md); md = re.sub(r"\n{3,}", "\n\n", md)
    return md.strip() + "\n"

if __name__ == "__main__":
    inp = pathlib.Path(sys.argv[1])
    outp = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else inp.with_suffix(".md")
    if outp == inp: outp = inp.parent / (inp.name + ".md")
    outp.write_text(convert(inp.read_text(encoding="utf-8")), encoding="utf-8")
    print(outp, outp.stat().st_size, "bytes")
