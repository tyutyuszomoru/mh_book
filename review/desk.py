#!/usr/bin/env python3
"""Book audit tool (review desk): a local web page where the author reads chapters,
leaves notes, suggests rewrites and approves paragraphs; plus CLI commands
Claude uses to pick the notes up.

    python3 review/desk.py serve [--port 8765]   start the desk (http://127.0.0.1:8765)
    python3 review/desk.py open [--ch ch01]       list open notes (for Claude)
    python3 review/desk.py reply N-0001 "text" [--status answered|resolved|open]
    python3 review/desk.py ids [ch01|all|cards]   add paragraph IDs to draft files (cards: c001…)

Standard library only. All review data lives in review/review.json (tracked in git).
The manuscript (chapters/*/*.md) is never modified by the server; only `ids` writes to it.
"""
import argparse, hashlib, json, os, re, sys, threading, datetime, mimetypes
from http.server import ThreadingHTTPServer, BaseHTTPRequestHandler
from urllib.parse import urlparse, parse_qs

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHAPTERS = os.path.join(ROOT, "chapters")
CARDS = os.path.join(ROOT, "cards")
STATIC = os.path.join(ROOT, "review", "static")
DATA = os.path.join(ROOT, "review", "review.json")
WORDS_PER_PAGE = 350
ID_RE = re.compile(r"^<!--\s*p:([A-Za-z0-9_-]+)\s*-->\s*$")
COMMENT_RE = re.compile(r"^<!--.*-->\s*$")
CH_RE = re.compile(r"^ch\d{2}-[a-z0-9-]+$")
FILE_RE = re.compile(r"^[A-Za-z0-9_-]+\.md$")
CARD_RE = re.compile(r"^[a-z0-9][a-z0-9-]*\.md$")   # cards/<slug>.md only: no subfolders, no _res/
KEY_RE = re.compile(r"^(_file|h:[0-9a-f]{10}|[A-Za-z0-9_-]{1,40})$")
NOTE_TYPES = {"comment", "question", "cut", "expand", "fact", "voice", "rewrite"}
NOTE_STATUS = {"open", "answered", "resolved"}
CHAPTER_STATUS = ["brief", "drafting", "author review", "revising", "approved"]
CARD_STATUS = ["draft", "author review", "revising", "approved"]
LOCK = threading.Lock()


def now():
    return datetime.datetime.now().isoformat(timespec="seconds")


# ---------- manuscript parsing ----------

def norm(text):
    return re.sub(r"\s+", " ", text).strip()


def text_hash(text):
    return hashlib.sha1(norm(text).encode("utf-8")).hexdigest()[:10]


def parse_blocks(text):
    """Split Markdown into blocks. Each block: kind, text, pid (or None), hash, key, line (0-based start)."""
    lines = text.split("\n")
    blocks, cur, start, pid = [], [], None, None

    def flush():
        nonlocal cur, start, pid
        if cur:
            body = "\n".join(cur)
            first = cur[0].lstrip()
            if first.startswith("#"): kind = "heading"
            elif first.startswith("|"): kind = "table"
            elif first.startswith("```"): kind = "code"
            elif first.startswith(">"): kind = "quote"
            elif re.match(r"^([-*+]|\d+\.)\s", first): kind = "list"
            else: kind = "para"
            h = text_hash(body)
            blocks.append({"kind": kind, "text": body, "pid": pid, "hash": h,
                           "key": pid or "h:" + h, "line": start})
        cur, start, pid = [], None, None

    i = 0
    while i < len(lines):
        line = lines[i]
        m = ID_RE.match(line)
        if m:
            flush(); pid = m.group(1); i += 1; continue
        if line.lstrip().startswith("```"):
            if not cur: start = i
            cur.append(line); i += 1
            while i < len(lines):
                cur.append(lines[i]); i += 1
                if lines[i - 1].lstrip().startswith("```"): break
            flush(); continue
        if not line.strip():
            flush(); i += 1; continue
        if COMMENT_RE.match(line) and not cur:
            i += 1; continue
        if line.lstrip().startswith("#"):
            keep = pid; flush(); pid = keep
            start = i; cur = [line]; flush(); i += 1; continue
        if not cur: start = i
        cur.append(line); i += 1
    flush()
    return blocks


def count_words(text):
    body = "\n".join(l for l in text.split("\n") if not COMMENT_RE.match(l))
    return len(re.findall(r"[A-Za-z0-9][\w'’‐-]*", body))


def target_words(brief_text):
    m = re.search(r"Target length:\**\s*(\d+)\s*[–-]\s*(\d+)", brief_text)
    if not m: return None
    return [int(m.group(1)) * WORDS_PER_PAGE, int(m.group(2)) * WORDS_PER_PAGE]


def chapter_dirs():
    return sorted(d for d in os.listdir(CHAPTERS)
                  if CH_RE.match(d) and os.path.isdir(os.path.join(CHAPTERS, d)))


def chapter_files(ch):
    files = [f for f in os.listdir(os.path.join(CHAPTERS, ch)) if FILE_RE.match(f)]
    order = {"draft.md": 0, "plan.md": 1, "brief.md": 2, "notes.md": 3, "research.md": 4, "extracts.md": 5}
    return sorted(files, key=lambda f: (order.get(f, 1), f))


def draft_files(ch):
    """Files that make up the chapter text: draft.md and any section files (NN-*.md)."""
    return [f for f in chapter_files(ch) if f == "draft.md" or re.match(r"^\d{2}[a-z]?-", f)]


def id_files(ch):
    """Files that get paragraph IDs: the chapter text plus the section plan."""
    return draft_files(ch) + (["plan.md"] if "plan.md" in chapter_files(ch) else [])


def read(path):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def card_files():
    if not os.path.isdir(CARDS): return []
    return sorted(f for f in os.listdir(CARDS) if CARD_RE.match(f) and os.path.isfile(os.path.join(CARDS, f)))


def safe_path(ch, f):
    if ch == "cards":
        if not CARD_RE.match(f or ""): raise ValueError("bad card path")
        p = os.path.join(CARDS, f)
        if not os.path.isfile(p): raise FileNotFoundError(p)
        return p
    if not (CH_RE.match(ch or "") and FILE_RE.match(f or "")): raise ValueError("bad path")
    p = os.path.join(CHAPTERS, ch, f)
    if not os.path.isfile(p): raise FileNotFoundError(p)
    return p


# ---------- review data ----------

def load():
    if not os.path.exists(DATA):
        return {"notes": [], "paragraphs": {}, "chapters": {}, "next": 1}
    with open(DATA, encoding="utf-8") as fh:
        return json.load(fh)


def save(data):
    tmp = DATA + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=1)
        fh.write("\n")
    os.replace(tmp, DATA)


def find_note(data, nid):
    for n in data["notes"]:
        if n["id"] == nid: return n
    raise KeyError(nid)


def chapter_title(ch):
    try:
        first = read(os.path.join(CHAPTERS, ch, "brief.md")).split("\n", 1)[0]
        return re.sub(r"^#\s*", "", first).strip()
    except OSError:
        return ch


def chapters_summary():
    data = load()
    out = []
    for ch in chapter_dirs():
        words = sum(count_words(read(os.path.join(CHAPTERS, ch, f))) for f in draft_files(ch))
        try: tgt = target_words(read(os.path.join(CHAPTERS, ch, "brief.md")))
        except OSError: tgt = None
        open_n = sum(1 for n in data["notes"] if n["ch"] == ch and n["status"] != "resolved")
        out.append({"ch": ch, "title": chapter_title(ch), "files": chapter_files(ch),
                    "words": words, "target": tgt, "open": open_n,
                    "status": data["chapters"].get(ch, "brief")})
    try: book = re.sub(r"^#\s*", "", read(os.path.join(ROOT, "README.md")).split("\n", 1)[0]).strip()
    except OSError: book = "The book"
    return {"chapters": out, "statuses": CHAPTER_STATUS, "wordsPerPage": WORDS_PER_PAGE, "book": book,
            "cards": cards_summary(data), "cardStatuses": CARD_STATUS}


def cards_summary(data):
    """One entry per card file: title, group (from the **Group:** line), status, open notes."""
    out, st = [], data.get("cards", {})
    for f in card_files():
        text = read(os.path.join(CARDS, f))
        m = re.search(r"^#\s+(.+)$", text, re.M); g = re.search(r"\*\*Group:\*\*\s*([^·\n]+)", text)
        out.append({"f": f, "title": m.group(1).strip() if m else f[:-3], "group": g.group(1).strip() if g else "",
                    "status": st.get(f, "draft"),
                    "open": sum(1 for n in data["notes"] if n["ch"] == "cards" and n["f"] == f and n["status"] != "resolved")})
    return out


# ---------- HTTP ----------

class Handler(BaseHTTPRequestHandler):
    server_version = "BookAuditTool/1.0"

    def log_message(self, fmt, *args):
        if "--quiet" not in sys.argv: super().log_message(fmt, *args)

    def send_json(self, obj, code=200):
        body = json.dumps(obj, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def fail(self, code, msg):
        self.send_json({"error": msg}, code)

    def body(self):
        n = int(self.headers.get("Content-Length") or 0)
        if n > 1_000_000: raise ValueError("body too large")
        return json.loads(self.rfile.read(n) or b"{}")

    def do_GET(self):
        u = urlparse(self.path); q = {k: v[0] for k, v in parse_qs(u.query).items()}
        try:
            if u.path in ("/", "/index.html"): return self.static("index.html")
            if u.path.startswith("/static/"): return self.static(u.path[len("/static/"):])
            if u.path == "/api/chapters": return self.send_json(chapters_summary())
            if u.path == "/api/file":
                text = read(safe_path(q.get("ch"), q.get("f")))
                return self.send_json({"ch": q["ch"], "f": q["f"], "blocks": parse_blocks(text),
                                       "words": count_words(text)})
            if u.path == "/api/search":
                terms = [t for t in q.get("q", "").lower().split() if len(t) >= 2]
                hits = []
                if terms:
                    sources = [(ch, f, os.path.join(CHAPTERS, ch, f)) for ch in chapter_dirs() for f in chapter_files(ch)]
                    sources += [("cards", f, os.path.join(CARDS, f)) for f in card_files()]
                    for ch, f, path in sources:
                            for b in parse_blocks(read(path)):
                                low = b["text"].lower()
                                if all(t in low for t in terms):
                                    score = sum(low.count(t) for t in terms) + (5 if ch != "cards" and f in draft_files(ch) else 0)
                                    hits.append({"ch": ch, "f": f, "key": b["key"], "text": norm(b["text"])[:400], "score": score})
                hits.sort(key=lambda h: -h["score"])
                return self.send_json({"hits": hits[:60]})
            if u.path == "/api/review":
                with LOCK: return self.send_json(load())
            return self.fail(404, "not found")
        except (ValueError, KeyError) as e: return self.fail(400, str(e))
        except FileNotFoundError: return self.fail(404, "file not found")

    def do_POST(self):
        if self.headers.get("Origin") not in (None, f"http://127.0.0.1:{self.server.server_port}",
                                               f"http://localhost:{self.server.server_port}"):
            return self.fail(403, "cross-origin request refused")
        u = urlparse(self.path)
        try:
            b = self.body()
            with LOCK:
                data = load()
                if u.path == "/api/note":
                    safe_path(b["ch"], b["f"])
                    if not KEY_RE.match(str(b.get("key", ""))): raise ValueError("bad paragraph key")
                    t = b.get("type", "comment")
                    if t not in NOTE_TYPES: raise ValueError("bad note type")
                    if not (str(b.get("text", "")).strip() or str(b.get("suggestion", "")).strip()):
                        raise ValueError("empty note")
                    note = {"id": f"N-{data['next']:04d}", "ch": b["ch"], "f": b["f"], "key": b["key"],
                            "hash": b.get("hash", ""), "quote": str(b.get("quote", ""))[:4000],
                            "type": t, "text": str(b.get("text", "")).strip(),
                            "suggestion": str(b.get("suggestion", "")).strip() or None,
                            "status": "open", "created": now(), "thread": []}
                    data["next"] += 1; data["notes"].append(note); save(data)
                    return self.send_json(note)
                m = re.match(r"^/api/note/(N-\d{4,})/(reply|status|delete)$", u.path)
                if m:
                    note = find_note(data, m.group(1))
                    if m.group(2) == "reply":
                        txt = str(b.get("text", "")).strip()
                        if not txt: raise ValueError("empty reply")
                        note["thread"].append({"by": "author", "text": txt, "at": now()})
                        if note["status"] == "answered": note["status"] = "open"
                    elif m.group(2) == "status":
                        if b.get("status") not in NOTE_STATUS: raise ValueError("bad status")
                        note["status"] = b["status"]
                    else:
                        if note["thread"]: raise ValueError("note has replies; resolve it instead")
                        data["notes"].remove(note); save(data); return self.send_json({"ok": True})
                    save(data); return self.send_json(note)
                if u.path == "/api/para":
                    safe_path(b["ch"], b["f"])
                    if not KEY_RE.match(str(b.get("key", ""))): raise ValueError("bad paragraph key")
                    k = f"{b['ch']}/{b['f']}#{b['key']}"
                    if b.get("approved"): data["paragraphs"][k] = {"approved": now(), "hash": b.get("hash", "")}
                    else: data["paragraphs"].pop(k, None)
                    save(data); return self.send_json({"ok": True})
                if u.path == "/api/card":
                    if b.get("f") not in card_files() or b.get("status") not in CARD_STATUS:
                        raise ValueError("bad card or status")
                    data.setdefault("cards", {})[b["f"]] = b["status"]; save(data)
                    return self.send_json({"ok": True})
                if u.path == "/api/chapter":
                    if b.get("ch") not in chapter_dirs() or b.get("status") not in CHAPTER_STATUS:
                        raise ValueError("bad chapter or status")
                    data["chapters"][b["ch"]] = b["status"]; save(data)
                    return self.send_json({"ok": True})
            return self.fail(404, "not found")
        except (ValueError, KeyError, json.JSONDecodeError) as e: return self.fail(400, str(e))
        except FileNotFoundError: return self.fail(404, "file not found")

    def static(self, name):
        p = os.path.normpath(os.path.join(STATIC, name))
        if not p.startswith(STATIC + os.sep) or not os.path.isfile(p): return self.fail(404, "not found")
        with open(p, "rb") as fh: body = fh.read()
        self.send_response(200)
        self.send_header("Content-Type", (mimetypes.guess_type(p)[0] or "application/octet-stream")
                         + ("; charset=utf-8" if p.endswith((".html", ".js", ".css")) else ""))
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers(); self.wfile.write(body)


# ---------- CLI for Claude ----------

def cmd_open(args):
    data = load()
    notes = [n for n in data["notes"] if n["status"] == "open" and (not args.ch or n["ch"].startswith(args.ch))]
    if not notes: print("No open notes."); return
    current = {}
    for n in notes:
        try:
            if (n["ch"], n["f"]) not in current:
                current[(n["ch"], n["f"])] = {b["key"]: b for b in parse_blocks(read(safe_path(n["ch"], n["f"])))}
            blk = current[(n["ch"], n["f"])].get(n["key"])
        except (OSError, ValueError): blk = None
        changed = "" if blk and blk["hash"] == n["hash"] else ("  [paragraph changed since note]" if blk else "  [paragraph no longer found]")
        print(f"=== {n['id']}  {n['ch']}/{n['f']}  #{n['key']}  ({n['type']}, {n['created']}){changed}")
        print("QUOTE: " + norm(n["quote"])[:600])
        if n["text"]: print("NOTE:  " + n["text"])
        if n["suggestion"]: print("SUGGESTED REWRITE:\n" + n["suggestion"])
        for t in n["thread"]: print(f"  - {t['by']} ({t['at']}): {t['text']}")
        print()
    print(f"{len(notes)} open note(s).")


def cmd_reply(args):
    with LOCK:
        data = load(); note = find_note(data, args.id)
        note["thread"].append({"by": "claude", "text": args.text, "at": now()})
        note["status"] = args.status
        save(data)
    print(f"{args.id}: replied, status={args.status}")


def add_ids(data, ch, f, path, prefix):
    """Give every block without an ID the next free <prefix>NNN. Existing IDs are never changed or reused."""
    text = read(path); blocks = parse_blocks(text)
    pat = re.compile(r"^" + prefix + r"(\d+)$")
    used = {int(pat.match(b["pid"]).group(1)) for b in blocks if b["pid"] and pat.match(b["pid"])}
    hw = data.setdefault("idmax", {})            # high-water mark per file: deleted IDs are never reused
    nxt = max(max(used, default=0), hw.get(f"{ch}/{f}", 0)) + 1; lines = text.split("\n"); added = 0; remap = {}
    missing = [b for b in blocks if not b["pid"]]
    for b in missing:
        b["newpid"] = f"{prefix}{nxt:03d}"; nxt += 1; remap["h:" + b["hash"]] = b["newpid"]
    for b in sorted(missing, key=lambda b: -b["line"]):
        lines.insert(b["line"], f"<!-- p:{b['newpid']} -->"); added += 1
    hw[f"{ch}/{f}"] = nxt - 1
    if added:
        with open(path, "w", encoding="utf-8") as fh: fh.write("\n".join(lines))
        for n in data["notes"]:
            if n["ch"] == ch and n["f"] == f and n["key"] in remap: n["key"] = remap[n["key"]]
        for k in list(data["paragraphs"]):
            pre, _, key = k.partition("#")
            if pre == f"{ch}/{f}" and key in remap: data["paragraphs"][f"{pre}#{remap[key]}"] = data["paragraphs"].pop(k)
        print(f"{ch}/{f}: {added} ID(s) added")


def cmd_ids(args):
    data = load()
    if args.ch == "cards":
        for f in card_files(): add_ids(data, "cards", f, os.path.join(CARDS, f), "c")
        save(data); return
    targets = chapter_dirs() if args.ch in (None, "all") else [c for c in chapter_dirs() if c.startswith(args.ch)]
    for ch in targets:
        for f in id_files(ch):
            add_ids(data, ch, f, os.path.join(CHAPTERS, ch, f), "p")
    save(data)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("serve"); s.add_argument("--port", type=int, default=8765); s.add_argument("--quiet", action="store_true")
    o = sub.add_parser("open"); o.add_argument("--ch")
    r = sub.add_parser("reply"); r.add_argument("id"); r.add_argument("text")
    r.add_argument("--status", default="answered", choices=sorted(NOTE_STATUS))
    i = sub.add_parser("ids"); i.add_argument("ch", nargs="?")
    a = ap.parse_args()
    if a.cmd == "serve":
        srv = ThreadingHTTPServer(("127.0.0.1", a.port), Handler)
        print(f"Book audit tool: http://127.0.0.1:{a.port}  (Ctrl+C to stop)")
        try: srv.serve_forever()
        except KeyboardInterrupt: print("\nstopped")
    elif a.cmd == "open": cmd_open(a)
    elif a.cmd == "reply": cmd_reply(a)
    elif a.cmd == "ids": cmd_ids(a)


if __name__ == "__main__":
    main()
