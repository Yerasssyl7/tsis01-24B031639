"""Builds submission/05_presentation.pptx (no dependencies: writes the OOXML parts directly).

Usage: python -I tools/build_pptx.py
Numbers on the slides are read from docs/tests.csv so they stay in sync with the test log.
"""
import csv
import pathlib
import zipfile
from xml.sax.saxutils import escape

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "submission" / "05_presentation.pptx"
EMU = 914400
W, H = 13.333, 7.5

TEAL, DARK, INK, MUTED, SOFT, WHITE, RED, AMBER = "0F766E", "0B2A2A", "1F2937", "4B5563", "E6F2F1", "FFFFFF", "B42318", "B45309"
FONT_HEAD, FONT_BODY = "Cambria", "Calibri"

tests = list(csv.DictReader(open(ROOT / "docs" / "tests.csv", encoding="utf-8")))
N_TESTS = len(tests)
N_PASS = sum(t["result"] == "PASS" for t in tests)
N_FAIL = N_TESTS - N_PASS


def e(v):
    return int(round(v * EMU))


class Slide:
    def __init__(self, bg=WHITE, notes=""):
        self.bg, self.shapes, self.notes, self.id = bg, [], notes, 2

    def _id(self):
        self.id += 1
        return self.id

    def box(self, x, y, w, h, fill=None, radius=False, shadow=False, name="Shape"):
        geom = "roundRect" if radius else "rect"
        fill_xml = f'<a:solidFill><a:srgbClr val="{fill}"/></a:solidFill>' if fill else "<a:noFill/>"
        eff = ('<a:effectLst><a:outerShdw blurRad="76200" dist="19050" dir="5400000" algn="t" rotWithShape="0">'
               '<a:srgbClr val="000000"><a:alpha val="18000"/></a:srgbClr></a:outerShdw></a:effectLst>') if shadow else ""
        adj = '<a:avLst><a:gd name="adj" fmla="val 8000"/></a:avLst>' if radius else "<a:avLst/>"
        i = self._id()
        self.shapes.append(
            f'<p:sp><p:nvSpPr><p:cNvPr id="{i}" name="{name} {i}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr><a:xfrm><a:off x="{e(x)}" y="{e(y)}"/><a:ext cx="{e(w)}" cy="{e(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="{geom}">{adj}</a:prstGeom>{fill_xml}<a:ln><a:noFill/></a:ln>{eff}</p:spPr>'
            f'<p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:endParaRPr lang="en-US"/></a:p></p:txBody></p:sp>')

    def circle(self, x, y, d, fill, text="", size=16, color=WHITE):
        i = self._id()
        self.shapes.append(
            f'<p:sp><p:nvSpPr><p:cNvPr id="{i}" name="Circle {i}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr><a:xfrm><a:off x="{e(x)}" y="{e(y)}"/><a:ext cx="{e(d)}" cy="{e(d)}"/></a:xfrm>'
            f'<a:prstGeom prst="ellipse"><a:avLst/></a:prstGeom><a:solidFill><a:srgbClr val="{fill}"/></a:solidFill><a:ln><a:noFill/></a:ln></p:spPr>'
            f'<p:txBody><a:bodyPr lIns="0" tIns="0" rIns="0" bIns="0" anchor="ctr"/><a:lstStyle/>'
            f'<a:p><a:pPr algn="ctr"/><a:r><a:rPr lang="en-US" sz="{size * 100}" b="1"><a:solidFill><a:srgbClr val="{color}"/></a:solidFill>'
            f'<a:latin typeface="{FONT_BODY}"/></a:rPr><a:t>{escape(text)}</a:t></a:r></a:p></p:txBody></p:sp>')

    def arrow(self, x, y, w, h, fill):
        i = self._id()
        self.shapes.append(
            f'<p:sp><p:nvSpPr><p:cNvPr id="{i}" name="Arrow {i}"/><p:cNvSpPr/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr><a:xfrm><a:off x="{e(x)}" y="{e(y)}"/><a:ext cx="{e(w)}" cy="{e(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="rightArrow"><a:avLst/></a:prstGeom><a:solidFill><a:srgbClr val="{fill}"/></a:solidFill><a:ln><a:noFill/></a:ln></p:spPr>'
            f'<p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:endParaRPr lang="en-US"/></a:p></p:txBody></p:sp>')

    def text(self, x, y, w, h, paras, size=16, color=INK, bold=False, font=FONT_BODY, align="l", anchor="t", bullets=False, space=6):
        """paras: list of strings or (string, {size,color,bold,italic}) tuples."""
        i = self._id()
        ps = []
        for p in paras:
            t, o = (p, {}) if isinstance(p, str) else p
            sz = o.get("size", size)
            col = o.get("color", color)
            b = ' b="1"' if o.get("bold", bold) else ""
            it = ' i="1"' if o.get("italic") else ""
            bu = (f'<a:pPr marL="285750" indent="-285750" algn="{align}"><a:spcAft><a:spcPts val="{space * 100}"/></a:spcAft>'
                  f'<a:buFont typeface="Arial"/><a:buChar char="&#8226;"/></a:pPr>') if bullets and not o.get("nobullet") else \
                f'<a:pPr algn="{align}"><a:spcAft><a:spcPts val="{space * 100}"/></a:spcAft><a:buNone/></a:pPr>'
            ps.append(f'<a:p>{bu}<a:r><a:rPr lang="en-US" sz="{sz * 100}"{b}{it} dirty="0"><a:solidFill><a:srgbClr val="{col}"/></a:solidFill>'
                      f'<a:latin typeface="{o.get("font", font)}"/><a:cs typeface="{o.get("font", font)}"/></a:rPr><a:t>{escape(t)}</a:t></a:r></a:p>')
        self.shapes.append(
            f'<p:sp><p:nvSpPr><p:cNvPr id="{i}" name="Text {i}"/><p:cNvSpPr txBox="1"/><p:nvPr/></p:nvSpPr>'
            f'<p:spPr><a:xfrm><a:off x="{e(x)}" y="{e(y)}"/><a:ext cx="{e(w)}" cy="{e(h)}"/></a:xfrm>'
            f'<a:prstGeom prst="rect"><a:avLst/></a:prstGeom><a:noFill/></p:spPr>'
            f'<p:txBody><a:bodyPr wrap="square" lIns="0" tIns="0" rIns="0" bIns="0" anchor="{anchor}"><a:normAutofit/></a:bodyPr><a:lstStyle/>{"".join(ps)}</p:txBody></p:sp>')

    def title(self, t, color=INK):
        self.text(0.6, 0.45, 12.1, 0.8, [t], size=34, bold=True, font=FONT_HEAD, color=color, anchor="ctr")

    def xml(self):
        return ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
                '<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
                'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
                'xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">'
                f'<p:cSld><p:bg><p:bgPr><a:solidFill><a:srgbClr val="{self.bg}"/></a:solidFill><a:effectLst/></p:bgPr></p:bg>'
                '<p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
                '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>'
                + "".join(self.shapes) + '</p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sld>')


def card(s, x, y, w, h, head, body, icon, icon_fill=TEAL, body_size=14):
    s.box(x, y, w, h, fill=WHITE, radius=True, shadow=True, name="Card")
    s.circle(x + 0.3, y + 0.3, 0.6, icon_fill, icon, size=15)
    s.text(x + 1.05, y + 0.3, w - 1.3, 0.6, [head], size=17, bold=True, anchor="ctr")
    s.text(x + 0.3, y + 1.1, w - 0.6, h - 1.3, body, size=body_size, color=MUTED, space=4)


def stat(s, x, y, w, value, label, color=TEAL):
    s.text(x, y, w, 1.1, [value], size=60, bold=True, color=color, font=FONT_HEAD, align="ctr", anchor="b")
    s.text(x, y + 1.2, w, 0.6, [label], size=14, color=MUTED, align="ctr")


slides = []

# 1 Title
s = Slide(bg=DARK, notes="Introduce myself and the assignment: a trilingual personal website made with AI tools and checked with real engineering evidence.")
s.circle(0.9, 1.2, 1.3, TEAL, "AY", size=30)
s.text(0.9, 2.9, 11.5, 1.2, ["Trilingual personal website"], size=44, bold=True, color=WHITE, font=FONT_HEAD)
s.text(0.9, 4.1, 11.5, 0.6, ["TSIS #01 · Software Engineering · KBTU"], size=20, color="A7D7D2")
s.text(0.9, 5.4, 11.5, 1.0, ["Amanbek Yerassyl · 24B031639 · Information Systems, 3rd year",
                             "github.com/Yerasssyl7/tsis01_24B031639"], size=16, color="D1E7E4")
slides.append(s)

# 2 Scope
s = Slide(bg="F7FAFA", notes="One static page in Kazakh, Russian and English. Eight sections. Only true facts; private data is left out on purpose.")
s.title("What the site is")
card(s, 0.6, 1.6, 3.9, 3.1, "Three languages", ["Kazakh (default), Russian, English", "Whole page, title and <html lang> switch", "Choice remembered, scroll position kept"], "KK")
card(s, 4.72, 1.6, 3.9, 3.1, "Eight sections", ["Intro, education, subjects, activities", "Projects: KinoTap, WSP analogue, Ortaq", "Plans, contact form, privacy note"], "8")
card(s, 8.84, 1.6, 3.9, 3.1, "Private by design", ["Only university e-mail and GitHub", "No phone, address, photo or grades", "No cookies, analytics or trackers"], "✓", icon_fill=INK)
s.box(0.6, 5.2, 12.1, 1.3, fill=SOFT, radius=True)
s.text(0.9, 5.3, 11.5, 1.1, ["Plain HTML, CSS and JavaScript · no framework, no build step · free hosting on InfinityFree over HTTPS"], size=16, anchor="ctr")
slides.append(s)

# 3 Process
s = Slide(notes="I followed the eight tasks of the assignment in order. Documents came first, so the AI prompt could contain every fact and constraint.")
s.title("Process: documents first, code second")
steps = [("T1", "Requirements", "15 FR · 12 AC"), ("T2", "Content & privacy", "public / omitted"),
         ("T3", "Design & UML", "sitemap, wireframes"), ("T4–5", "Bolt.new + fixes", "plain HTML/CSS/JS"),
         ("T6", "Testing", f"{N_TESTS} recorded runs"), ("T7", "AI review", "12 findings"), ("T8", "Launch", "InfinityFree, HTTPS")]
cw = 1.62
for k, (tag, name, sub) in enumerate(steps):
    x = 0.6 + k * (cw + 0.18)
    s.circle(x + (cw - 0.9) / 2, 2.0, 0.9, TEAL if k < 6 else MUTED, tag, size=14)
    s.text(x, 3.15, cw, 0.8, [name], size=15, bold=True, align="ctr")
    s.text(x, 3.95, cw, 0.9, [sub], size=13, color=MUTED, align="ctr")
s.box(0.6, 5.3, 12.1, 1.3, fill=SOFT, radius=True)
s.text(0.9, 5.45, 11.5, 1.0, ["Two iterations: 3–4 Dec (working trilingual site), 5–6 Dec (quality, review, launch). Every step is a commit."],
       size=16, color=INK, anchor="ctr")
slides.append(s)

# 4 Architecture
s = Slide(bg="F7FAFA", notes="No framework and no build step: the files in src are uploaded as they are. All translations are in one dictionary.")
s.title("Architecture: four plain files")
files = [("index.html", "Content in Kazakh, data-i18n keys"), ("i18n.js", "kk / ru / en dictionary, 81 keys each"),
         ("app.js", "Language switch, menu, form, reveal"), ("styles.css", "Mobile-first, one 768 px breakpoint")]
for k, (f, d) in enumerate(files):
    y = 1.6 + k * 1.2
    s.box(0.6, y, 4.6, 1.0, fill=WHITE, radius=True, shadow=True)
    s.text(0.85, y + 0.12, 4.2, 0.4, [f], size=17, bold=True, color=TEAL, font="Consolas")
    s.text(0.85, y + 0.55, 4.2, 0.4, [d], size=13, color=MUTED)
s.arrow(5.45, 3.4, 0.8, 0.5, TEAL)
s.text(6.6, 1.6, 6.1, 0.5, ["Design decisions"], size=20, bold=True)
s.text(6.6, 2.25, 6.1, 4.4, [
    ("One page with anchors — simple, fast, works without a router", {}),
    ("JS dictionary instead of three HTML copies — one source of layout", {}),
    ("Plain CSS, no framework — small, no CDN, no build", {}),
    ("mailto: form — free host blocks PHP mail(), nothing stored", {}),
], size=16, bullets=True, space=10)
slides.append(s)

# 5 Bolt output
s = Slide(notes="Bolt said the site was finished. The main feature did not work. This is the most important lesson of the project.")
s.title("Bolt.new said “done”. It was not.")
stat(s, 0.6, 1.7, 3.0, "0", "language buttons that worked", RED)
stat(s, 3.65, 1.7, 3.0, "4", "Kazakh language errors", AMBER)
stat(s, 6.7, 1.7, 3.0, "3", "invented claims removed", AMBER)
stat(s, 9.75, 1.7, 3.0, "1", "foreign image in meta tags", AMBER)
s.box(0.6, 4.4, 12.1, 1.6, fill=SOFT, radius=True)
s.text(0.9, 4.5, 11.5, 1.4, [
    ("The code for translations existed, but no click handler was attached to KK / RU / EN.", {"bold": True}),
    ("Reading the code did not reveal it — opening the page in a browser did. Lesson: AI output has to be run, not only read.", {}),
], size=16, space=8, anchor="ctr")
slides.append(s)

# 6 Testing
s = Slide(bg="F7FAFA", notes="Every acceptance criterion has at least one test. Failures are kept in the log together with the fix and the retest.")
s.title("Testing: real runs, failures included")
stat(s, 0.6, 1.6, 3.0, str(N_TESTS), "recorded test runs")
stat(s, 3.65, 1.6, 3.0, str(N_PASS), "passed")
stat(s, 6.7, 1.6, 3.0, str(N_FAIL), "failed (kept in the log)", RED)
stat(s, 9.75, 1.6, 3.0, "46/46", "static checks, one command")
s.text(0.6, 4.4, 12.1, 2.4, [
    "Page jumped 48 px on language switch → section anchoring → 0 px in 9 cases",
    "375 px phone: no horizontal scroll, menu closes after a tap, 44 px buttons",
    "Contrast ≥ 6.75 : 1 for text; form errors in the current language",
    "Live: https://24b031639.freedev.app (checked 2026-12-06). Tested by another person on iPhone 16; desktop Firefox pending",
], size=16, bullets=True, space=8)
slides.append(s)

# 7 Review
s = Slide(notes="A separate AI agent reviewed the code without edit rights. I decided on every finding and retested each change.")
s.title("Independent AI review: 12 findings")
for k, (n, lab, col) in enumerate([("9", "accepted", TEAL), ("2", "corrected", AMBER), ("1", "rejected", MUTED)]):
    x = 0.6 + k * 1.95
    s.circle(x, 1.7, 1.5, col, n, size=40)
    s.text(x - 0.2, 3.35, 1.9, 0.5, [lab], size=15, color=MUTED, align="ctr")
s.text(6.6, 1.6, 6.1, 4.9, [
    ("Accepted: errors now follow the language switch; focus returns to the menu button; input borders 4.8 : 1", {}),
    ("Corrected: security headers added, but HSTS waits until HTTPS on the free host is proven", {}),
    ("Rejected: renaming the three “GitHub” links — the project card already gives the context", {}),
    ("The reviewer missed the git history and linked repositories — my own scan found two issues", {"bold": True}),
], size=15, bullets=True, space=10)
s.box(0.6, 5.2, 12.1, 1.3, fill=SOFT, radius=True)
s.text(0.9, 5.3, 11.5, 1.1, ["The reviewer could read but not edit. Every accepted change has a retest (T-22…T-27, commit 4cd3415)."], size=16, anchor="ctr")
slides.append(s)

# 8 Security
s = Slide(bg="F7FAFA", notes="No back end, no secrets in the site. Two problems were found outside the site code and are documented honestly.")
s.title("Security and privacy")
card(s, 0.6, 1.6, 5.9, 3.3, "In the site", [
    "HTTPS redirect, CSP, nosniff, Referrer-Policy",
    "Form values only go into an encoded mailto: link",
    "Text set with textContent — no XSS path",
    "Only the chosen language in localStorage"], "✓", body_size=15)
card(s, 6.8, 1.6, 5.9, 3.3, "Found outside the site", [
    "Personal Gmail visible in commit metadata (D-07)",
    "KinoTap repository: committed SQLite database and Django development key (D-08)",
    "Both documented; fixing them is my next action"], "!", icon_fill=RED, body_size=15)
s.box(0.6, 5.2, 12.1, 1.3, fill=SOFT, radius=True)
s.text(0.9, 5.3, 11.5, 1.1, ["No back end, database, login or API key in the site — there is nothing secret to leak from it."], size=16, anchor="ctr")
slides.append(s)

# 9 Lessons
s = Slide(bg=DARK, notes="Close with the main lesson and what I will do next.")
s.text(0.9, 0.9, 11.5, 0.9, ["What I learned"], size=40, bold=True, color=WHITE, font=FONT_HEAD)
s.text(0.9, 2.2, 11.5, 3.2, [
    "AI is fast at a first draft and confident when it is wrong",
    "Writing requirements first made one prompt enough",
    "A claim is only true when a test or a commit shows it",
    "Privacy problems hide in places nobody looks: commit metadata, old projects",
], size=20, color="E5F2F0", bullets=True, space=12)
s.text(0.9, 5.7, 11.5, 0.8, ["Next: clean KinoTap, switch to the GitHub no-reply e-mail, test with a classmate"],
       size=16, color="A7D7D2")
slides.append(s)

# ---- package ----
NS_P = 'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"'
HDR = '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>'
REL = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"


def rels(items):
    return HDR + '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">' + "".join(
        f'<Relationship Id="{i}" Type="{REL}/{t}" Target="{tg}"/>' for i, t, tg in items) + "</Relationships>"


THEME = HDR + f'''<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="TSIS01">
<a:themeElements><a:clrScheme name="TSIS01">
<a:dk1><a:srgbClr val="{INK}"/></a:dk1><a:lt1><a:srgbClr val="FFFFFF"/></a:lt1><a:dk2><a:srgbClr val="{DARK}"/></a:dk2><a:lt2><a:srgbClr val="F7FAFA"/></a:lt2>
<a:accent1><a:srgbClr val="{TEAL}"/></a:accent1><a:accent2><a:srgbClr val="{AMBER}"/></a:accent2><a:accent3><a:srgbClr val="{RED}"/></a:accent3>
<a:accent4><a:srgbClr val="{MUTED}"/></a:accent4><a:accent5><a:srgbClr val="0B5D57"/></a:accent5><a:accent6><a:srgbClr val="A7D7D2"/></a:accent6>
<a:hlink><a:srgbClr val="{TEAL}"/></a:hlink><a:folHlink><a:srgbClr val="0B5D57"/></a:folHlink></a:clrScheme>
<a:fontScheme name="TSIS01"><a:majorFont><a:latin typeface="{FONT_HEAD}"/><a:ea typeface=""/><a:cs typeface=""/></a:majorFont>
<a:minorFont><a:latin typeface="{FONT_BODY}"/><a:ea typeface=""/><a:cs typeface=""/></a:minorFont></a:fontScheme>
<a:fmtScheme name="Office"><a:fillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:fillStyleLst>
<a:lnStyleLst><a:ln w="6350"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln><a:ln w="12700"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln><a:ln w="19050"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln></a:lnStyleLst>
<a:effectStyleLst><a:effectStyle><a:effectLst/></a:effectStyle><a:effectStyle><a:effectLst/></a:effectStyle><a:effectStyle><a:effectLst/></a:effectStyle></a:effectStyleLst>
<a:bgFillStyleLst><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:bgFillStyleLst>
</a:fmtScheme></a:themeElements><a:objectDefaults/><a:extraClrSchemeLst/></a:theme>'''

EMPTY_TREE = ('<p:spTree><p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>'
              '<p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr></p:spTree>')
MASTER = HDR + f'''<p:sldMaster {NS_P}><p:cSld><p:bg><p:bgRef idx="1001"><a:schemeClr val="bg1"/></p:bgRef></p:bg>{EMPTY_TREE}</p:cSld>
<p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/>
<p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst>
<p:txStyles><p:titleStyle><a:lvl1pPr><a:defRPr sz="3600"><a:latin typeface="+mj-lt"/></a:defRPr></a:lvl1pPr></p:titleStyle>
<p:bodyStyle><a:lvl1pPr><a:defRPr sz="1600"><a:latin typeface="+mn-lt"/></a:defRPr></a:lvl1pPr></p:bodyStyle>
<p:otherStyle><a:lvl1pPr><a:defRPr sz="1600"><a:latin typeface="+mn-lt"/></a:defRPr></a:lvl1pPr></p:otherStyle></p:txStyles></p:sldMaster>'''
LAYOUT = HDR + f'''<p:sldLayout {NS_P} type="blank" preserve="1"><p:cSld name="Blank">{EMPTY_TREE}</p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:sldLayout>'''


def notes_xml(i, text):
    return HDR + f'''<p:notes {NS_P}><p:cSld>{EMPTY_TREE[:-len("</p:spTree>")]}
<p:sp><p:nvSpPr><p:cNvPr id="2" name="Slide Image"/><p:cNvSpPr><a:spLocks noGrp="1" noRot="1" noChangeAspect="1"/></p:cNvSpPr><p:nvPr><p:ph type="sldImg"/></p:nvPr></p:nvSpPr><p:spPr/></p:sp>
<p:sp><p:nvSpPr><p:cNvPr id="3" name="Notes"/><p:cNvSpPr><a:spLocks noGrp="1"/></p:cNvSpPr><p:nvPr><p:ph type="body" idx="1"/></p:nvPr></p:nvSpPr><p:spPr/>
<p:txBody><a:bodyPr/><a:lstStyle/><a:p><a:r><a:rPr lang="en-US"/><a:t>{escape(text)}</a:t></a:r></a:p></p:txBody></p:sp></p:spTree></p:cSld><p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr></p:notes>'''


NOTES_MASTER = HDR + f'''<p:notesMaster {NS_P}><p:cSld><p:bg><p:bgRef idx="1001"><a:schemeClr val="bg1"/></p:bgRef></p:bg>{EMPTY_TREE}</p:cSld>
<p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/></p:notesMaster>'''


def build():
    n = len(slides)
    ct = (HDR + '<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">'
          '<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>'
          '<Default Extension="xml" ContentType="application/xml"/>'
          '<Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presentation.main+xml"/>'
          '<Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>'
          '<Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>'
          '<Override PartName="/ppt/notesMasters/notesMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.notesMaster+xml"/>'
          '<Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>'
          '<Override PartName="/ppt/theme/theme2.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>'
          '<Override PartName="/ppt/presProps.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.presProps+xml"/>'
          '<Override PartName="/ppt/viewProps.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.viewProps+xml"/>'
          '<Override PartName="/ppt/tableStyles.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.tableStyles+xml"/>'
          '<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>'
          '<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>'
          + "".join(f'<Override PartName="/ppt/slides/slide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slide+xml"/>'
                    f'<Override PartName="/ppt/notesSlides/notesSlide{i}.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.notesSlide+xml"/>'
                    for i in range(1, n + 1)) + "</Types>")
    pres = (HDR + f'<p:presentation {NS_P} saveSubsetFonts="1">'
            '<p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst>'
            f'<p:notesMasterIdLst><p:notesMasterId r:id="rId{n + 6}"/></p:notesMasterIdLst>'
            '<p:sldIdLst>' + "".join(f'<p:sldId id="{255 + i}" r:id="rId{i + 1}"/>' for i in range(1, n + 1)) + '</p:sldIdLst>'
            f'<p:sldSz cx="{e(W)}" cy="{e(H)}"/><p:notesSz cx="6858000" cy="9144000"/><p:defaultTextStyle/></p:presentation>')
    pres_rels = rels([("rId1", "slideMaster", "slideMasters/slideMaster1.xml")]
                     + [(f"rId{i + 1}", "slide", f"slides/slide{i}.xml") for i in range(1, n + 1)]
                     + [(f"rId{n + 2}", "theme", "theme/theme1.xml"), (f"rId{n + 3}", "presProps", "presProps.xml"),
                        (f"rId{n + 4}", "viewProps", "viewProps.xml"), (f"rId{n + 5}", "tableStyles", "tableStyles.xml"),
                        (f"rId{n + 6}", "notesMaster", "notesMasters/notesMaster1.xml")])
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", ct)
        z.writestr("_rels/.rels", rels([("rId1", "officeDocument", "ppt/presentation.xml"),
                                        ("rId2", "metadata/core-properties", "docProps/core.xml"),
                                        ("rId3", "extended-properties", "docProps/app.xml")])
                   .replace(f"{REL}/metadata/core-properties", "http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties"))
        z.writestr("docProps/core.xml", HDR + '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
                   'xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:dcterms="http://purl.org/dc/terms/" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
                   '<dc:title>TSIS #01 — Trilingual personal website</dc:title><dc:creator>Amanbek Yerassyl</dc:creator></cp:coreProperties>')
        z.writestr("docProps/app.xml", HDR + '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/extended-properties">'
                   f'<Application>tools/build_pptx.py</Application><Slides>{n}</Slides></Properties>')
        z.writestr("ppt/presentation.xml", pres)
        z.writestr("ppt/_rels/presentation.xml.rels", pres_rels)
        z.writestr("ppt/presProps.xml", HDR + f'<p:presentationPr {NS_P}/>')
        z.writestr("ppt/viewProps.xml", HDR + f'<p:viewPr {NS_P}><p:normalViewPr><p:restoredLeft sz="15620"/><p:restoredTop sz="94660"/></p:normalViewPr><p:gridSpacing cx="76200" cy="76200"/></p:viewPr>')
        z.writestr("ppt/tableStyles.xml", HDR + '<a:tblStyleLst xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" def="{5C22544A-7EE6-4342-B048-85BDC9FD1C3A}"/>')
        z.writestr("ppt/theme/theme1.xml", THEME)
        z.writestr("ppt/theme/theme2.xml", THEME)
        z.writestr("ppt/slideMasters/slideMaster1.xml", MASTER)
        z.writestr("ppt/slideMasters/_rels/slideMaster1.xml.rels", rels([("rId1", "slideLayout", "../slideLayouts/slideLayout1.xml"), ("rId2", "theme", "../theme/theme1.xml")]))
        z.writestr("ppt/slideLayouts/slideLayout1.xml", LAYOUT)
        z.writestr("ppt/slideLayouts/_rels/slideLayout1.xml.rels", rels([("rId1", "slideMaster", "../slideMasters/slideMaster1.xml")]))
        z.writestr("ppt/notesMasters/notesMaster1.xml", NOTES_MASTER)
        z.writestr("ppt/notesMasters/_rels/notesMaster1.xml.rels", rels([("rId1", "theme", "../theme/theme2.xml")]))
        for i, s in enumerate(slides, 1):
            z.writestr(f"ppt/slides/slide{i}.xml", s.xml())
            z.writestr(f"ppt/slides/_rels/slide{i}.xml.rels", rels([("rId1", "slideLayout", "../slideLayouts/slideLayout1.xml"),
                                                                    ("rId2", "notesSlide", f"../notesSlides/notesSlide{i}.xml")]))
            z.writestr(f"ppt/notesSlides/notesSlide{i}.xml", notes_xml(i, s.notes))
            z.writestr(f"ppt/notesSlides/_rels/notesSlide{i}.xml.rels", rels([("rId1", "notesMaster", "../notesMasters/notesMaster1.xml"),
                                                                              ("rId2", "slide", f"../slides/slide{i}.xml")]))
    print(f"{OUT.relative_to(ROOT)}: {n} slides, {OUT.stat().st_size // 1024} KB")


if __name__ == "__main__":
    build()
