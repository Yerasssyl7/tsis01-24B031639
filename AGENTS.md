# Agent instructions

Instructions for any AI coding agent (Claude Code, Bolt.new, Copilot, etc.) working in this
repository.

## Scope

- Personal website of Amanbek Yerassyl (KBTU, Information Systems, 3rd year) in Kazakh,
  Russian and English. Static files only, deployed to InfinityFree `htdocs` over HTTPS.
- In scope: `src/` (site), `docs/` (engineering evidence), `ai/` (AI exchange records),
  `submission/`, `tools/`.
- Out of scope: backend code, databases, authentication, analytics, CSS/JS frameworks,
  npm packages, external CDNs or fonts.
- Content facts come only from `docs/02_content_privacy.md`. Never invent achievements,
  skills, grades or experiences. Never add a phone number, address, grades, documents or
  photos of people.

## Commands

```powershell
# Serve the site locally
python -m http.server 8765 --directory src

# Static checks: markers, translation keys, http:// URLs, alt text
python -I tools/check_site.py src

# Browser checks in headless Edge or Chrome (needs the local server above)
node tools/edge_test.mjs "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" docs/evidence

# Redraw the diagram pictures (docs/diagrams/*.svg) after changing a diagram
python -I tools/build_diagrams.py

# Build 01_Report.pdf and 03_AI_Evidence.pdf from the Markdown sources (diagram pictures are embedded)
python -I tools/build_pdfs.py

# Build 05_presentation.pptx (numbers are read from docs/tests.csv)
python -I tools/build_pptx.py
```

## Conventions

- Files are UTF-8 with LF line endings.
- Semantic HTML; one stylesheet `src/css/styles.css` (mobile-first, breakpoint 768 px,
  colours as CSS custom properties); no inline styles or inline event handlers.
- Every visible string has a `data-i18n` key (attributes: `data-i18n-attr="attr:key"`).
  Keys in `src/js/i18n.js` must be identical for `kk`, `ru` and `en`; the Kazakh text is also
  written in the HTML as the no-JavaScript default.
- Required markers must not be renamed: `data-testid="lang-kk|lang-ru|lang-en"`,
  `data-testid="menu"`, `data-section="intro|education|subjects|activities|projects|plans|contact|privacy"`.
- All URLs use `https://`. External links use `rel="noopener"`.
- IDs in docs: `FR-xx`, `NFR-xx`, `US-xx`, `AC-xx`, `T-xx`, `R-xx`; keep them stable.
- Commits: small, meaningful messages that name the task (e.g. `T6: …`).

## Acceptance criteria

The full list is in `docs/requirements.csv` (AC-01 … AC-12). A change is done when:

- `python -I tools/check_site.py src` reports no errors;
- switching KK/RU/EN changes all text, `<html lang>`, title and meta description;
- at 375 px width there is no horizontal scrolling and the menu works;
- the contact form shows errors in the current language and opens `mailto:` when valid;
- the hosted site opens over HTTPS with no broken links or missing assets;
- `docs/tests.csv` is updated with the tests you ran.

- Public repository: no secrets or private data.
- All hosting platforms, URLs and assets use HTTPS.
