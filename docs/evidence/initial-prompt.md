# Initial prompt for the vibe-coding platform

- Platform: Bolt.new (free plan)
- Date sent: _fill in when sent_
- Prepared from: `docs/01_requirements.md`, `docs/requirements.csv`, `docs/02_content_privacy.md`,
  `docs/03_design.md` (prompt drafted with Claude Code, see `ai/exchange-02.md`)
- The text between the lines below is the exact prompt pasted into Bolt.new.

---

Build a personal website as PLAIN STATIC FILES: HTML, CSS and vanilla JavaScript.
Do NOT use React, Vue, Vite, TypeScript, Tailwind, Bootstrap, npm packages, a build step, external CDNs or external fonts. The output files are uploaded as-is to free PHP hosting (InfinityFree htdocs) over HTTPS. If the preview needs a server, use only a minimal static server; it is not part of the deliverable.

## Files to create (exact structure)
```
index.html
404.html
.htaccess
css/styles.css
js/i18n.js
js/app.js
```

## Owner and facts (use ONLY these facts, invent nothing)
- Name: Amanbek Yerassyl (Kazakh: Аманбек Ерасыл, Russian: Аманбек Ерасыл)
- 3rd-year student, Information Systems, Kazakh-British Technical University (KBTU), Almaty
- Previous school: Bilim-Innovation Lyceum (BIL), Shymkent
- Completed subjects: Web Development; Object-Oriented Programming; Databases; Introduction to Machine Learning
- Hobbies: reading books; walking while listening to music. Extra skill: some past experience with AutoCAD
- Achievements / extracurricular: none listed yet. Do not invent any; the activities section shows hobbies and skills only
- Projects:
  1. KinoTap — movie catalogue website, Web Development course project, a learning project. https://github.com/Yerasssyl7/Web-Dev-Project
  2. WSP analogue — student re-creation of the KBTU WSP student portal, Object-Oriented Programming course project, not affiliated with KBTU. https://github.com/Yerasssyl7/OOP-project
  3. Ortaq — platform for renting items across Kazakhstan, in active development. https://github.com/Yerasssyl7/Ortaq
- Plans: build a career in the IT industry
- Contact: e-mail ye_amanbek@kbtu.kz, GitHub https://github.com/Yerasssyl7
- NEVER add a phone number, address, grades, photos of people, or placeholder text like "Lorem ipsum".

## Page structure (one page, sections in this order)
Each section is `<section id="X" data-section="X" aria-labelledby="X-title">` with an `<h2 id="X-title">`:
intro, education, subjects, activities, projects, plans, contact, privacy.
- intro: a round monogram "AY" made with CSS (no photo), name as `<h1>`, one-line role, 2–3 sentence introduction.
- education: KBTU + major + year, and the previous school, as a small timeline.
- subjects: 4 cards, each with the subject name and one honest sentence about what it covers; mark which project came from it.
- activities: hobbies and AutoCAD experience.
- projects: 3 cards with name, course/context, one-sentence description, status ("course project" / "in development") and a "GitHub" link (`target="_blank" rel="noopener"`).
- plans: short paragraph about a career in IT.
- contact: mailto link to the e-mail, GitHub link, and a contact form (see below).
- privacy: short statement: the site collects no personal data, uses no cookies or trackers, stores only the chosen language in the browser's localStorage; contact form data is not sent by the site.
- Header: "AY" logo link to top, `<nav>` with anchor links to all 8 sections, three language buttons, and a menu button for mobile. Add a "skip to content" link. Footer with © 2026 Amanbek Yerassyl.

## Required markers (an automated checker depends on these EXACT attributes)
- Language buttons on every page: `<button data-testid="lang-kk">KK</button>`, `data-testid="lang-ru"`, `data-testid="lang-en"`. They stay visible in the header on mobile too.
- Mobile menu button: `data-testid="menu"`, with `aria-expanded` and `aria-controls`.
- Switching language must set `<html lang>` to `kk`, `ru` or `en`.
- `<meta charset="utf-8">`, `<meta name="viewport" content="width=device-width, initial-scale=1">`, a meaningful `<title>` and `<meta name="description">` on both pages.
- Every `<img>` (if any) has a meaningful `alt`. No `http://` URLs anywhere.
- At 375 px width there must be NO horizontal scrolling.

## Three languages: Kazakh (kk, default), Russian (ru), English (en)
- `index.html` contains the Kazakh text by default, so the page is readable without JavaScript.
- Every translatable element has `data-i18n="key"`; translatable attributes use `data-i18n-attr="placeholder:key"` / `"aria-label:key"` / `"alt:key"` (comma-separated if several).
- `js/i18n.js` defines `const I18N = { kk: {...}, ru: {...}, en: {...} }` with IDENTICAL keys in all three languages, covering ALL visible text: navigation, headings, body text, buttons, form labels, placeholders, validation messages, aria-labels, the page title (`meta.title`) and meta description (`meta.description`), and the 404 page text.
- Write natural, correct Kazakh using Kazakh letters (ә, ғ, қ, ң, ө, ұ, ү, һ, і) — not Russian words in Kazakh grammar.
- `js/app.js`, `LanguageSwitcher`:
  - initial language: saved `localStorage.lang` → else browser language if kk/ru/en → else kk;
  - `setLanguage(code)`: replace texts and attributes, set `document.documentElement.lang`, `document.title`, meta description, set `aria-pressed="true"` on the active button and `false` on others, save to localStorage;
  - wrap every localStorage access in try/catch;
  - do not change the scroll position when switching.

## Other behaviour (js/app.js, no libraries)
- MobileMenu: below 768 px the nav is hidden behind the menu button; the button toggles it and updates `aria-expanded`; clicking a nav link closes the menu; Escape closes it.
- ContactForm: fields name, e-mail (optional), message. On submit, prevent default and validate: name required, message required and at least 10 characters, e-mail format if filled. Show errors next to fields in the CURRENT language (from I18N), link them with `aria-describedby`, focus the first invalid field. If valid, build `mailto:ye_amanbek@kbtu.kz?subject=...&body=...` with encodeURIComponent and open it. Nothing is sent to any server.
- RevealAnimation: sections fade/slide in using IntersectionObserver; completely disabled when `prefers-reduced-motion: reduce`.
- Smooth anchor scrolling with an offset for the sticky header.

## 404.html
Same header with the three language buttons (same script), a short "page not found" message and a link back to the home page, in all three languages through I18N.

## .htaccess
```
ErrorDocument 404 /404.html
RewriteEngine On
RewriteCond %{HTTPS} off
RewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]
```

## Visual design
- Original, calm and professional; inspired by minimal personal sites (lots of white space, clear typography), NOT a copy of any existing site.
- System font stack only. One accent colour (deep teal, e.g. #0f766e) on a near-white background; dark text #1f2937. Text contrast must meet WCAG AA.
- Mobile-first CSS with custom properties in `:root`; single breakpoint at 768 px; cards in 1 column on mobile, 2 columns (subjects) / 3 columns (projects) on desktop.
- Visible `:focus-visible` outlines, touch targets at least 44×44 px, sticky header.
- Optional dark mode via `prefers-color-scheme`, keeping AA contrast.

## Code quality
- Semantic HTML (`header`, `nav`, `main`, `section`, `footer`), no inline styles, no inline event handlers.
- Short comments explaining each JS module. No unused code, no console errors.

When done, list every file you created and any requirement you could not meet.

---

## First usable output

Saved after Bolt.new responds:

- `docs/evidence/first-output/` — the files exactly as first generated (downloaded from Bolt.new)
- `docs/evidence/first-output-response.md` — Bolt's complete chat reply
- Screenshot of the first preview: `docs/evidence/first-output.png`
