"""Draws SVG pictures of the Mermaid diagrams in docs/diagrams/ (no dependencies).

Usage: python -I tools/build_diagrams.py
The .mmd files stay the editable source; these SVGs are hand-laid-out renderings of the same
content so the PDF report can show them without running Mermaid. Keep both in sync.
"""
import pathlib
from xml.sax.saxutils import escape

OUT = pathlib.Path(__file__).resolve().parent.parent / "docs" / "diagrams"
FONT = "Segoe UI, Arial, sans-serif"
INK, MUTED, TEAL, SOFT, LINE = "#1f2937", "#4b5563", "#0f766e", "#e6f2f1", "#64748b"


class Svg:
    def __init__(self, w, h, title):
        self.w, self.h, self.parts = w, h, [f"<title>{escape(title)}</title>"]

    def add(self, s):
        self.parts.append(s)

    def text(self, x, y, s, size=13, weight="normal", color=INK, anchor="start", italic=False):
        st = ' font-style="italic"' if italic else ""
        self.add(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{color}" text-anchor="{anchor}"{st}>{escape(s)}</text>')

    def box(self, x, y, w, lines, head=None, stereo=None, fill="#ffffff", stroke=TEAL, rx=8):
        h = 12 + (22 if head else 0) + (16 if stereo else 0) + 18 * len(lines) + (6 if head and lines else 0)
        self.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
        cy = y + 18
        if stereo:
            self.text(x + w / 2, cy, f"«{stereo}»", 11, color=MUTED, anchor="middle", italic=True)
            cy += 16
        if head:
            self.text(x + w / 2, cy + 2, head, 14, "bold", anchor="middle")
            cy += 22
            if lines:
                self.add(f'<line x1="{x}" y1="{cy - 10}" x2="{x + w}" y2="{cy - 10}" stroke="{stroke}" stroke-width="1"/>')
                cy += 6
        for ln in lines:
            self.text(x + (10 if head else w / 2), cy, ln, 12.5, anchor="start" if head else "middle", color=INK if head else MUTED)
            cy += 18
        return h

    def arrow(self, x1, y1, x2, y2, dashed=False, label=None, head="filled", color=LINE, lx=None, ly=None):
        dash = ' stroke-dasharray="6 4"' if dashed else ""
        marker = ' marker-end="url(#a)"' if head == "filled" else (' marker-end="url(#o)"' if head == "open" else "")
        self.add(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{color}" stroke-width="1.4"{dash}{marker}/>')
        if label:
            mx, my = (lx if lx is not None else (x1 + x2) / 2), (ly if ly is not None else (y1 + y2) / 2 - 5)
            self.add(f'<rect x="{mx - len(label) * 3.3 - 4}" y="{my - 12}" width="{len(label) * 6.6 + 8}" height="16" fill="#ffffff" opacity="0.9"/>')
            self.text(mx, my, label, 11, color=MUTED, anchor="middle")

    def save(self, name):
        defs = (f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                f'<path d="M0,0 L10,5 L0,10 z" fill="{LINE}"/></marker>'
                f'<marker id="o" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse">'
                f'<path d="M0,0 L10,5 L0,10" fill="none" stroke="{LINE}" stroke-width="1.4"/></marker></defs>')
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {self.w} {self.h}" width="{self.w}" height="{self.h}" font-family="{FONT}" role="img">'
               f'{defs}<rect width="100%" height="100%" fill="#ffffff"/>' + "".join(self.parts) + "</svg>\n")
        (OUT / name).write_text(svg, encoding="utf-8", newline="\n")
        print(f"docs/diagrams/{name}")


def sitemap():
    s = Svg(1200, 600, "Sitemap: one page with eight sections, plus 404 page")
    s.box(470, 20, 260, ["index.html (https://<subdomain>/)"], head="Home page", fill=SOFT)
    s.box(880, 20, 290, ["lang-kk | lang-ru | lang-en", "on every page"], head="Language switcher", fill="#fff7ed", stroke="#b45309")
    s.arrow(880, 50, 732, 50, dashed=True, label="switches view", lx=806, ly=42)
    sections = [("#intro", "name, introduction"), ("#education", "KBTU, IS, BIL Shymkent"), ("#subjects", "Web Dev, OOP, DB, ML"),
                ("#activities", "hobbies, AutoCAD"), ("#projects", "KinoTap, WSP analogue, Ortaq"), ("#plans", "career in IT"),
                ("#contact", "KBTU e-mail, GitHub, form"), ("#privacy", "privacy statement")]
    for i, (h, d) in enumerate(sections):
        x, y = 30 + (i % 4) * 290, 150 + (i // 4) * 120
        s.box(x, y, 270, [d], head=h)
        s.arrow(600, 92, x + 135, y, color="#94a3b8")
    for i, (name, g) in enumerate([("KinoTap", "Web-Dev-Project"), ("WSP analogue", "OOP-project"), ("Ortaq", "Ortaq")]):
        s.box(30 + i * 235, 440, 220, [f"/Yerasssyl7/{g}"], head=f"{name} on GitHub", stroke=LINE)
        s.arrow(165, 328, 140 + i * 235, 440, dashed=True)
    s.box(740, 440, 170, ["visitor's own app"], head="Mail client", stroke=LINE)
    s.arrow(745, 328, 825, 440, dashed=True, label="mailto", lx=800, ly=385)
    s.box(940, 440, 230, ["trilingual message", "link back to home"], head="404.html", fill="#fef2f2", stroke="#b42318")
    s.arrow(1055, 440, 732, 75, label="link home", lx=1010, ly=400)
    s.text(30, 585, "Language is a view state (kk | ru | en), not a separate URL. Dashed lines: external links.", 12, color=MUTED)
    s.save("sitemap.svg")


def sequence():
    parts = [("Visitor", "actor"), ("RU button", "lang-ru"), ("LanguageSwitcher", "app.js"),
             ("t() / I18N", "app.js, i18n.js"), ("Document", "DOM"), ("localStorage", "browser")]
    msgs = [(0, 1, "click RU", False), (1, 2, 'setLanguage("ru", persist = true)', False),
            (2, 4, "remember section at top of screen", False), (2, 3, 'is "ru" known?', False),
            ("alt", "[language exists]"),
            (2, 4, "set html lang = ru", False), (2, 3, "t(key) for every data-i18n element", False), (3, 2, "Russian texts", True),
            (2, 4, "replace texts, placeholders, aria-labels", False), (2, 4, "title, meta description, aria-pressed", False),
            (2, 4, "scroll back: section stays in place", False), (2, 5, 'save lang = "ru" (only after a click)', False),
            (4, 0, "page in Russian, same position", True),
            ("else", "[unknown code]"), (2, 4, "fall back to Kazakh (kk)", False)]
    h = 110 + 34 * len(msgs) + 40
    s = Svg(1200, h, "Sequence: visitor switches the language")
    xs = [90 + i * 204 for i in range(len(parts))]
    for x, (n, sub) in zip(xs, parts):
        s.box(x - 90, 20, 180, [sub], head=n, fill=SOFT if n != "Visitor" else "#fff7ed", stroke=TEAL if n != "Visitor" else "#b45309")
        s.add(f'<line x1="{x}" y1="78" x2="{x}" y2="{h - 20}" stroke="#cbd5e1" stroke-width="1.2" stroke-dasharray="4 4"/>')
    y = 110
    frame_top = None
    for m in msgs:
        if m[0] in ("alt", "else"):
            if m[0] == "alt":
                frame_top = y - 18
            else:
                s.add(f'<line x1="{xs[2] - 110}" y1="{y - 18}" x2="{xs[5] + 100}" y2="{y - 18}" stroke="#b45309" stroke-dasharray="5 4"/>')
            s.text(xs[2] - 100, y - 2, f"{m[0]} {m[1]}", 11.5, "bold", "#b45309")
            y += 34
            continue
        a, b, label, ret = m
        x1, x2 = xs[a], xs[b]
        s.arrow(x1, y, x2 - (8 if x2 > x1 else -8), y, dashed=ret, label=label, head="open" if ret else "filled", lx=(x1 + x2) / 2, ly=y - 6)
        y += 34
    s.add(f'<rect x="{xs[2] - 110}" y="{frame_top}" width="{xs[5] - xs[2] + 195}" height="{y - frame_top - 14}" fill="none" stroke="#b45309" stroke-width="1.2"/>')
    s.text(30, h - 4, "localStorage access is wrapped in try/catch: if storage is blocked the site still works and just forgets the choice.", 12, color=MUTED)
    s.save("sequence-language-switch.svg")


def classes():
    s = Svg(1200, 700, "Class / component diagram of the front-end")
    B = {}

    def node(key, x, y, w, head, stereo, lines, **kw):
        h = s.box(x, y, w, lines, head=head, stereo=stereo, **kw)
        B[key] = (x, y, w, h)

    node("index", 20, 20, 300, "index.html", "page", ["header: nav, lang buttons, menu button", "eight sections with data-section", "footer"], fill=SOFT)
    node("404", 20, 200, 300, "404.html", "page", ["trilingual 404 message", "link to home"], fill=SOFT)
    node("css", 20, 360, 300, "styles.css", "stylesheet", ["CSS custom properties", "mobile-first, breakpoint 768 px", "prefers-reduced-motion rules"], fill=SOFT)
    node("ls", 450, 20, 300, "LanguageSwitcher", "module app.js", ["+init()", "+detectLanguage() string", "+setLanguage(code, persist)", "+findTopSection() section"])
    node("menu", 450, 220, 300, "MobileMenu", "module app.js", ["+init()", "+open()", "+close() returns focus", "+updateLabel(key)"])
    node("form", 450, 420, 300, "ContactForm", "module app.js", ["+init() builds mailto link", "+validate() bool"])
    node("reveal", 450, 570, 300, "RevealAnimation", "module app.js", ["+init()", "disabled if reduced motion"])
    node("t", 880, 120, 300, "t(key)", "function in app.js", ["returns text in current language", "falls back to kk, warns in console"])
    node("i18n", 880, 300, 300, "I18N", "module i18n.js", ["kk, ru, en dictionaries", "81 keys per language"])
    node("store", 880, 450, 300, "localStorage", "browser", ["lang (only after a choice)"], stroke=LINE)
    node("mail", 880, 580, 300, "Mail client", "external", ["opened by mailto: link"], stroke=LINE)

    def right(k):
        x, y, w, h = B[k]
        return x + w, y + h / 2

    def left(k):
        x, y, w, h = B[k]
        return x, y + h / 2

    s.arrow(*right("index"), *left("ls"), dashed=True, label="script")
    s.arrow(*right("404"), 450, 70, dashed=True, label="script", lx=385, ly=150)
    s.arrow(170, 290, 170, 360, dashed=True, label="link")
    s.arrow(170, 110, 170, 200, dashed=True, color="#cbd5e1")
    s.arrow(750, 80, 880, 150, label="texts")
    s.arrow(750, 270, 880, 175, label="label")
    s.arrow(750, 460, 880, 200, label="errors", lx=790, ly=395)
    s.arrow(1030, 194, 1030, 300, label="reads", lx=1060, ly=250)
    s.arrow(750, 100, 880, 480, label="saves", lx=872, ly=430)
    s.arrow(750, 470, 880, 610, dashed=True, label="mailto", lx=820, ly=560)
    s.arrow(450, 600, 320, 80, dashed=True, color="#cbd5e1")
    s.text(20, 690, "Static site: no server code and no database. Solid arrow: uses; dashed arrow: loads or opens.", 12, color=MUTED)
    s.save("class-components.svg")


if __name__ == "__main__":
    sitemap()
    sequence()
    classes()
