# Design

Status: final for v1.0. No design checkpoint was held (see `docs/08_checkpoints.md`).

## Sitemap and wireframes

| Artifact | File |
| --- | --- |
| Sitemap | [`diagrams/sitemap.mmd`](diagrams/sitemap.mmd) (source), [`diagrams/sitemap.svg`](diagrams/sitemap.svg) (picture) |
| Desktop wireframe (1280 px) | [`diagrams/wireframe-desktop.svg`](diagrams/wireframe-desktop.svg) |
| Mobile wireframe (375 px, menu closed and open) | [`diagrams/wireframe-mobile.svg`](diagrams/wireframe-mobile.svg) |

![Sitemap: one page with eight sections, 404 page and external links](diagrams/sitemap.svg)

![Desktop wireframe, 1280 px](diagrams/wireframe-desktop.svg)

![Mobile wireframe, 375 px, menu closed and open](diagrams/wireframe-mobile.svg)

The site is one main page (`index.html`) with eight anchored sections, plus a trilingual
`404.html`. Section order follows how a reader gets to know a person: who I am → where I study →
what I learned → what I do besides study → what I built → where I am going → how to reach me →
how my data is handled.

## UML diagrams

All diagram sources are editable text (Mermaid `.mmd`, PlantUML `.puml`) and render on GitHub
(Mermaid) or at plantuml.com (PlantUML). The pictures below (`.svg`) are drawn from the same content
by `python -I tools/build_diagrams.py`, so the report shows them without any online renderer.

| Diagram | Type | File | Requirements covered |
| --- | --- | --- | --- |
| Use cases of visitors and owner | Use-case | [`diagrams/use-case.puml`](diagrams/use-case.puml) | FR-01…FR-15 |
| Switching the language | Sequence | [`diagrams/sequence-language-switch.mmd`](diagrams/sequence-language-switch.mmd) | FR-03, FR-04, FR-14 |
| Front-end structure | Class / component | [`diagrams/class-components.mmd`](diagrams/class-components.mmd) | NFR-05 |

![Sequence diagram: the visitor switches the language](diagrams/sequence-language-switch.svg)

![Class / component diagram of the front-end](diagrams/class-components.svg)

## Architecture and page structure

Static front-end only: HTML + CSS + vanilla JavaScript, served as files from InfinityFree `htdocs`.
There is no server-side code, no database and no build step, so `src/` is exactly what gets
uploaded.

```
src/
  index.html        main page, all eight sections, default text in Kazakh
  404.html          error page, uses the same header and language switcher
  .htaccess         ErrorDocument 404 /404.html, force HTTPS redirect
  css/styles.css    single stylesheet, mobile-first
  js/i18n.js        translation dictionary { kk: {...}, ru: {...}, en: {...} }
  js/app.js         LanguageSwitcher, MobileMenu, ContactForm, RevealAnimation
  img/              only optimised own images or SVG icons listed in LICENSES.md
```

Each section is a `<section id="…" data-section="…" aria-labelledby="…">` with an `<h2>`.
The header contains a `<nav>` with anchor links, the three language buttons and, below 768 px,
the menu button. Landmarks: `<header>`, `<main>`, `<footer>`, plus a "skip to content" link.

## Navigation

- Desktop: horizontal nav bar with anchor links; header stays sticky at the top.
- Mobile (< 768 px): nav collapses behind a button `data-testid="menu"` with `aria-expanded`;
  choosing a link scrolls to the section and closes the menu (AC-08).
- Every section is one tap from the menu, so any content is at most 2 interactions away (NFR-03).
- External project links open GitHub over HTTPS with `rel="noopener"`.
- `404.html` has the same header (including language buttons) and a link back to the home page.

## Language switching

1. Every translatable element carries `data-i18n="key"` (text), or `data-i18n-attr="alt:key"`,
   `placeholder:key`, `aria-label:key` for attributes.
2. `js/i18n.js` holds one dictionary per language with **the same keys**; a small check in
   development warns if a key is missing in any language.
3. On click of `lang-kk|lang-ru|lang-en`, `LanguageSwitcher.setLanguage(code)` replaces all texts,
   sets `<html lang>`, `document.title` and the meta description, marks the pressed button with
   `aria-pressed="true"`, and saves the choice (see sequence diagram).
4. Initial language: saved choice → else browser language if it is kk/ru/en → else Kazakh.
5. Scroll position is not changed when switching, so the visitor is not "lost" (AC-02).
6. The HTML file itself contains the Kazakh text, so the page is readable even if JavaScript fails.
7. All files are saved as UTF-8 and declare `<meta charset="utf-8">` (NFR-08).

## Storage

- No database and no server storage. Content lives in `index.html` (Kazakh) and `js/i18n.js`
  (all three languages).
- The only stored value is `lang` in the visitor's `localStorage`. Access is wrapped in
  `try/catch`, so a blocked storage only disables "remember language" (FR-14), nothing else.
- The contact form is not stored or sent by the site: it builds a `mailto:` link and opens the
  visitor's mail client (C-08).
- Source of truth for code and documents: this Git repository (also the backup, NFR-04/T6).

## Design decisions and trade-offs

### DD-01: One page with sections instead of several pages

| | One page (chosen) | Separate page per section |
| --- | --- | --- |
| Language switch | One script, one place, no lost position | Must map each page to its translation |
| Navigation | Anchor links, instant | Full page loads |
| Grader markers | All `data-section` blocks in one document | Must be repeated per page |
| Downside | Long page on mobile; one `<title>` for all sections | Better per-page titles and SEO |

Chosen because the content is short (eight sections), and it keeps the switcher and tests simple.
The long-page downside is reduced by the sticky header, the mobile menu and section anchors.

### DD-02: Client-side dictionary (`i18n.js`) instead of three copies of the HTML

| | JS dictionary (chosen) | `/kk/`, `/ru/`, `/en/` copies |
| --- | --- | --- |
| Maintenance | Layout written once; text in one file | Every layout change repeated 3 times |
| Consistency | Same keys enforce same structure | Easy for translations to drift apart |
| No JavaScript | Only Kazakh is visible | All languages work without JS |
| Search engines | Index only the Kazakh version | Index all three |

Chosen because maintainability and consistent structure across translations are explicit
requirements (NFR-05, T5). The no-JS limitation is documented as a known limitation.

### DD-03: Plain CSS instead of a CSS framework (Bootstrap / Tailwind)

Plain CSS with custom properties keeps the page small (NFR-06), avoids loading assets from a
third-party CDN (fewer HTTPS and privacy risks) and removes a license entry. Trade-off: I write the
responsive grid and the mobile menu myself instead of reusing framework components.

### DD-04: `mailto:` contact form instead of a PHP mail form

InfinityFree restricts PHP `mail()`, and a server-side form would need spam protection and would
store or forward visitor data. A `mailto:` form needs no server code and stores nothing. Trade-off:
it only works if the visitor has a mail client or webmail handler configured, so the plain e-mail
address is also shown next to the form.

## Reused components

| Component | Source | License | Where used |
| --- | --- | --- | --- |
| None at this stage | — | — | All layout, scripts and icons are written for this site |

If an icon set or font is added during implementation, it is listed here and in `LICENSES.md`
with its source, owner and license before the commit that adds it.
