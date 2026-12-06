# Project memory

## Product intent & audience

- Static personal site for Amanbek Yerassyl (KBTU Information Systems student, Almaty): one-page portfolio + 404 page, deployed as plain files to free PHP hosting (InfinityFree htdocs) over HTTPS.
- Audience: recruiters, classmates, general visitors; trilingual (Kazakh default, Russian, English).
- No backend: contact form opens a pre-filled `mailto:ye_amanbek@kbtu.kz`; nothing is sent to any server.

## Brand personality & voice

- Calm, professional, honest; modest tone — no invented achievements, no filler content (no "Lorem ipsum").
- Trilingual voice: natural Kazakh with proper Kazakh letters (ә, ғ, қ, ң, ө, ұ, ү, һ, і), not Russian-in-Kazakh-grammar.

## Visual design & UX direction

- Minimal personal-site aesthetic: lots of white space, system font stack only, no external fonts/CDNs.
- Palette: deep teal accent #0f766e, near-white background, dark text #1f2937; WCAG AA contrast; optional dark mode via `prefers-color-scheme`.
- Mobile-first CSS, custom properties in `:root`, single breakpoint 768px; subject cards 1→2 cols, project cards 1→3 cols; 8px spacing scale.
- Accessibility: skip-to-content link, semantic landmarks, `aria-labelledby` sections, `:focus-visible` outlines, ≥44×44px touch targets, sticky header with scroll-offset for anchors.
- Motion: IntersectionObserver reveal (fade/slide); fully disabled under `prefers-reduced-motion`.
- Hard constraints: no horizontal scroll at 375px, no `http://` URLs anywhere, no `<img>` tags (monogram "AY" is CSS-drawn, no photos of people).

## Decisions, constraints & rationale

- Tech stack is fixed: HTML + CSS + vanilla JS only; no React/Vite/TypeScript/Tailwind/Bootstrap/npm/build step. Deliverable is exactly: `index.html`, `404.html`, `.htaccess`, `css/styles.css`, `js/i18n.js`, `js/app.js`.
- `index.html` ships with Kazakh text hardcoded so the page works without JavaScript; i18n swaps texts via `data-i18n` / `data-i18n-attr` keys.
- `js/i18n.js` holds `const I18N = { kk, ru, en }` with identical key sets covering all visible text incl. `meta.title`, `meta.description`, form validation messages, aria-labels and 404 text.
- Language resolution: `localStorage.lang` (try/catch-wrapped) → browser language (kk/ru/en) → kk; `setLanguage` updates texts, `html[lang]`, title, meta description, `aria-pressed`, saves to localStorage; preserves scroll position.
- Required stable test hooks (automated checker depends on them): language buttons `data-testid="lang-kk|lang-ru|lang-en"` (visible in mobile header), menu button `data-testid="menu"` with `aria-expanded`/`aria-controls`.
- Mobile nav below 768px behind menu button; closes on link click and Escape.
- Form validation in current language: name required, message required ≥10 chars, optional e-mail format; errors via `aria-describedby`, focus first invalid field; valid submit opens `mailto:` with `encodeURIComponent`.
- `.htaccess` fixed: 404 document + HTTP→HTTPS 301 redirect. All links `https://` (`rel="noopener"` on GitHub links).
- Facts are locked to the user-provided list only: no phone, address, grades, photos, or invented achievements (activities = hobbies + AutoCAD experience only). Footer: © 2026.
- External GitHub links: KinoTap, WSP analogue (not affiliated with KBTU), Ortaq (in active development); KinoTap/WSP marked as course projects.

## Open questions & assumptions

- 375px no-scroll and sticky-header anchor offset are implemented in CSS but were not screenshot-verified in this environment; assume correct pending a real-browser check.
- Contact form's `mailto:` assumes the user's mail client handles it; no server-side fallback exists by design.
- SVG icons: an `xmlns` attribute may match a naive `http://` grep — it is not an outbound URL; no actual `http://` links exist.