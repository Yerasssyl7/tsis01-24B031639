"""Static checks for the website in src/ (no dependencies).

Usage: python -I tools/check_site.py src
Exit code 0 when every check passes, 1 otherwise.
"""
import json
import pathlib
import re
import sys

SRC = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else "src")
PAGES = ["index.html", "404.html"]
SECTIONS = ["intro", "education", "subjects", "activities", "projects", "plans", "contact", "privacy"]
results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))


# 1. Translation dictionaries: same keys in every language
i18n = (SRC / "js" / "i18n.js").read_text(encoding="utf-8")
blocks = re.split(r"\n  (kk|ru|en): \{", i18n)
keys = {blocks[i]: set(re.findall(r'"([\w.]+)":', blocks[i + 1])) for i in range(1, len(blocks), 2)}
check("i18n: kk, ru, en present", set(keys) == {"kk", "ru", "en"}, sorted(keys))
check("i18n: identical keys", keys.get("kk") == keys.get("ru") == keys.get("en"),
      {l: len(k) for l, k in keys.items()})
kk_values = dict(re.findall(r'"([\w.]+)": "((?:[^"\\]|\\.)*)"', blocks[2]))
check("i18n: kk text uses Kazakh letters", re.search("[әғқңөұүһі]", " ".join(kk_values.values())))

used = set()
for page in PAGES:
    html = (SRC / page).read_text(encoding="utf-8")
    used |= set(re.findall(r'data-i18n="([^"]+)"', html))
    used |= {k for a in re.findall(r'data-i18n-attr="([^"]+)"', html) for k in re.findall(r":([\w.]+)", a)}

    check(f"{page}: utf-8 charset", '<meta charset="utf-8">' in html)
    check(f"{page}: viewport meta", 'name="viewport"' in html)
    check(f"{page}: non-empty <title>", re.search(r"<title>[^<]{5,}</title>", html))
    check(f"{page}: meta description", 'name="description"' in html)
    for t in ["lang-kk", "lang-ru", "lang-en", "menu"]:
        n = html.count(f'data-testid="{t}"')
        check(f"{page}: exactly one data-testid={t}", n == 1, n)
    imgs = re.findall(r"<img\b[^>]*>", html)
    check(f"{page}: every <img> has alt", all(re.search(r'\balt="[^"]+"', i) for i in imgs), len(imgs))
    insecure = re.findall(r'(?:href|src)="http://[^"]*"', html)
    check(f"{page}: no http:// href/src", not insecure, insecure)
    check(f"{page}: html lang declared", re.search(r'<html lang="(kk|ru|en)">', html))
    if page == "index.html":
        found = re.findall(r'data-section="(\w+)"', html)
        check("index.html: all eight data-section blocks", found == SECTIONS, found)
        for m in re.finditer(r'<a\b[^>]*target="_blank"[^>]*>', html):
            check("index.html: target=_blank has rel=noopener", "noopener" in m.group(0), m.group(0)[:60])

check("i18n: every key used in HTML exists", not (used - keys.get("kk", set())), sorted(used - keys.get("kk", set())))

# 2. Files referenced by pages exist
for page in PAGES:
    html = (SRC / page).read_text(encoding="utf-8")
    for ref in re.findall(r'(?:href|src)="(/?(?:css|js)/[^"]+|/?favicon\.svg)"', html):
        check(f"{page}: asset {ref} exists", (SRC / ref.lstrip("/")).exists(), ref)

# 3. No secrets or private data patterns in the site files
private = re.compile(r"(\+?7[\s-]?\(?7\d{2}\)?[\s-]?\d{3}[\s-]?\d{2}[\s-]?\d{2}|@gmail\.com|password|api[_-]?key|secret)", re.I)
for f in SRC.rglob("*"):
    if f.is_file() and f.suffix in {".html", ".js", ".css", ".svg", ".htaccess"} or f.name == ".htaccess":
        hits = private.findall(f.read_text(encoding="utf-8"))
        check(f"{f.relative_to(SRC).as_posix()}: no phone/gmail/secret patterns", not hits, hits)

failed = [r for r in results if not r[1]]
for name, ok, detail in results:
    print(("PASS " if ok else "FAIL ") + name + ("" if ok else f"  -> {detail}"))
print(f"\n{len(results) - len(failed)}/{len(results)} checks passed")
sys.exit(1 if failed else 0)
