"""Builds submission/01_Report.pdf and submission/03_AI_Evidence.pdf from the Markdown docs.

Usage: python -I tools/build_pdfs.py
No Python packages needed. Uses a small Markdown subset converter and headless Chrome or Edge
(--print-to-pdf). Set CHROME=<path> to choose the browser.
"""
import base64
import csv
import html
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "submission"

REPORT = [
    "README.md",
    "docs/01_requirements.md",
    "docs/02_content_privacy.md",
    "docs/03_design.md",
    "docs/04_testing.md",
    "docs/06_deployment.md",
    "docs/07_reflection.md",
    "docs/08_checkpoints.md",
]
EVIDENCE = ["docs/05_ai_review.md"] + sorted(p.relative_to(ROOT).as_posix() for p in (ROOT / "ai").glob("exchange-*.md"))

CSS = """
@page { size: A4; margin: 16mm 14mm; }
figure { margin: 8px 0 14px; break-inside: avoid; }
figure img { width: 100%; max-height: 235mm; object-fit: contain; border: 1px solid #e5e7eb; }
figcaption { font-size: 9pt; color: #6b7280; margin-top: 3px; }
body { font: 10.5pt/1.45 "Segoe UI", Arial, sans-serif; color: #1f2937; }
h1 { font-size: 18pt; border-bottom: 2px solid #0f766e; padding-bottom: 4px; margin-top: 0; }
h2 { font-size: 13.5pt; color: #0b5d57; margin-top: 18px; }
h3 { font-size: 11.5pt; }
table { border-collapse: collapse; width: 100%; margin: 8px 0; font-size: 8.8pt; }
th, td { border: 1px solid #cbd5e1; padding: 3px 5px; vertical-align: top; text-align: left; }
th { background: #e6f2f1; }
code { font: 9pt Consolas, monospace; background: #f1f5f9; padding: 0 2px; }
pre { font: 8.5pt/1.35 Consolas, monospace; background: #f8fafc; border: 1px solid #e2e8f0;
      padding: 6px 8px; white-space: pre-wrap; word-break: break-word; }
blockquote { border-left: 3px solid #94a3b8; margin: 6px 0; padding: 2px 10px; color: #475569; }
.doc { page-break-before: always; }
.doc:first-of-type { page-break-before: auto; }
.src { color: #64748b; font-size: 8.5pt; margin-bottom: 6px; }
.cover { text-align: center; padding-top: 70mm; }
.cover h1 { border: 0; font-size: 24pt; }
"""


def inline(text):
    parts = re.split(r"(\[`[^`]+`\]\([^)\s]+\)|`[^`]+`)", text)
    out = []
    for part in parts:
        link = re.fullmatch(r"\[`([^`]+)`\]\(([^)\s]+)\)", part)
        if link:
            out.append(f'<a href="{html.escape(link.group(2))}"><code>{html.escape(link.group(1))}</code></a>')
            continue
        if part.startswith("`") and part.endswith("`") and len(part) > 1:
            out.append("<code>" + html.escape(part[1:-1]) + "</code>")
            continue
        s = html.escape(part, quote=False)
        s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
        s = re.sub(r"(?<![\w*])_(.+?)_(?!\w)", r"<em>\1</em>", s)
        s = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", s)
        s = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", r'<a href="\2">\1</a>', s)
        out.append(s)
    return "".join(out)


def figure(alt, path, base):
    """Embeds an image line `![alt](path)` as a data URI so the PDF needs no external files."""
    f = (base / path).resolve()
    mime = {".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg"}[f.suffix.lower()]
    data = base64.b64encode(f.read_bytes()).decode("ascii")
    return (f'<figure><img src="data:{mime};base64,{data}" alt="{html.escape(alt)}">'
            f"<figcaption>{html.escape(alt)}</figcaption></figure>")


def md_to_html(md, base=ROOT):
    """Converts the Markdown subset used in this repository."""
    lines = md.replace("\r\n", "\n").split("\n")
    if lines and lines[0] == "---":  # front matter -> small table
        end = lines.index("---", 1)
        rows = [l.split(":", 1) for l in lines[1:end] if ":" in l]
        lines = ["| Field | Value |", "| --- | --- |"] + [f"| {k.strip()} | {v.strip()} |" for k, v in rows] + [""] + lines[end + 1:]
    out, i = [], 0
    while i < len(lines):
        line = lines[i]
        fence = re.match(r"^(`{3,})", line)
        if fence:
            ticks = fence.group(1)
            j = i + 1
            while j < len(lines) and not lines[j].startswith(ticks):
                j += 1
            out.append("<pre>" + html.escape("\n".join(lines[i + 1:j])) + "</pre>")
            i = j + 1
            continue
        img = re.match(r"^!\[([^\]]*)\]\(([^)\s]+)\)\s*$", line)
        if img:
            out.append(figure(img.group(1), img.group(2), base))
            i += 1
            continue
        h = re.match(r"^(#{1,6})\s+(.*)", line)
        if h:
            n = len(h.group(1))
            out.append(f"<h{n}>{inline(h.group(2))}</h{n}>")
            i += 1
            continue
        if line.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in re.split(r"(?<!\\)\|", lines[i].strip())[1:-1]]
                if not all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            t = ["<table>"]
            for r, cells in enumerate(rows):
                tag = "th" if r == 0 else "td"
                t.append("<tr>" + "".join(f"<{tag}>{inline(c)}</{tag}>" for c in cells) + "</tr>")
            out.append("".join(t) + "</table>")
            continue
        if line.startswith(">"):
            block = []
            while i < len(lines) and lines[i].startswith(">"):
                block.append(lines[i][1:].lstrip())
                i += 1
            out.append("<blockquote>" + md_to_html("\n".join(block)) + "</blockquote>")
            continue
        if re.match(r"^\s*([-*]|\d+\.)\s+", line):
            ordered = bool(re.match(r"^\s*\d+\.", line))
            items = []
            while i < len(lines) and (re.match(r"^\s*([-*]|\d+\.)\s+", lines[i]) or (lines[i].startswith("  ") and items)):
                m = re.match(r"^(\s*)([-*]|\d+\.)\s+(.*)", lines[i])
                if m:
                    items.append([len(m.group(1)), m.group(3)])
                else:
                    items[-1][1] += " " + lines[i].strip()
                i += 1
            tag = "ol" if ordered else "ul"
            out.append(f"<{tag}>" + "".join(
                f'<li style="margin-left:{indent * 8}px">{inline(text)}</li>' for indent, text in items) + f"</{tag}>")
            continue
        if not line.strip():
            i += 1
            continue
        para = []
        while i < len(lines) and lines[i].strip() and not re.match(r"^(#|\||>|```|!\[|\s*([-*]|\d+\.)\s)", lines[i]):
            para.append(lines[i].strip())
            i += 1
        out.append("<p>" + inline(" ".join(para)) + "</p>")
    return "\n".join(out)


def csv_table(path):
    with open(ROOT / path, encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    t = ["<table>"]
    for r, row in enumerate(rows):
        tag = "th" if r == 0 else "td"
        t.append("<tr>" + "".join(f"<{tag}>{html.escape(c)}</{tag}>" for c in row) + "</tr>")
    return "".join(t) + "</table>"


def build(title, subtitle, files, extra_csv, target):
    body = [f'<section class="cover"><h1>{html.escape(title)}</h1><p>{html.escape(subtitle)}</p>'
            '<p>Amanbek Yerassyl · 24B031639 · KBTU, Software Engineering</p>'
            '<p>https://github.com/Yerasssyl7/tsis01-24B031639</p></section>']
    for f in files:
        md = (ROOT / f).read_text(encoding="utf-8")
        body.append(f'<section class="doc"><div class="src">{html.escape(f)}</div>{md_to_html(md, (ROOT / f).parent)}</section>')
    for name, path in extra_csv:
        body.append(f'<section class="doc"><div class="src">{path}</div><h1>{name}</h1>{csv_table(path)}</section>')
    page = f'<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>{html.escape(title)}</title><style>{CSS}</style></head><body>{"".join(body)}</body></html>'
    with tempfile.TemporaryDirectory() as tmp:
        src = pathlib.Path(tmp) / "doc.html"
        src.write_text(page, encoding="utf-8")
        subprocess.run([browser(), "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                        f"--user-data-dir={tmp}/profile", f"--print-to-pdf={target}", src.as_uri()],
                       check=True, capture_output=True, timeout=120)
    print(f"{target.relative_to(ROOT)}: {target.stat().st_size // 1024} KB")


def browser():
    candidates = [os.environ.get("CHROME"),
                  r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                  r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                  shutil.which("google-chrome"), shutil.which("chromium"), shutil.which("msedge")]
    for c in candidates:
        if c and pathlib.Path(c).exists():
            return c
    sys.exit("Chrome or Edge not found; set CHROME=<path>")


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    build("TSIS #01 — Engineering Report", "Trilingual personal website",
          REPORT, [("Requirements (requirements.csv)", "docs/requirements.csv"), ("Test runs (tests.csv)", "docs/tests.csv")],
          OUT / "01_Report.pdf")
    build("TSIS #01 — AI Evidence", "AI workflow, agentic review and AI exchanges",
          EVIDENCE, [], OUT / "03_AI_Evidence.pdf")
