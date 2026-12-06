---
id: 6
date: 2026-12-05
tool: Claude Code sub-agent (general-purpose, started by the main agent)
model: Claude Opus 5.5 (claude-opus-5-5)
stage: review
---
## Prompt summary

Independent review of all of `src/` against the requirements, in four areas (requirements, security,
accessibility, maintainability). The reviewer could read but was told not to edit.

## Exact prompt

````text
You are reviewing a small static personal website for a university Software Engineering assignment. Review the code; do NOT edit any files.

Repository root: <repo root> (local path removed)

Context to read first:
- docs/requirements.csv (FR, NFR, US, AC with IDs)
- docs/03_design.md (architecture and decisions)
- AGENTS.md (conventions)

Code to review (all of it): src/index.html, src/404.html, src/.htaccess, src/css/styles.css, src/js/i18n.js, src/js/app.js, src/favicon.svg

Constraints: plain HTML/CSS/vanilla JS, no frameworks, hosted on InfinityFree (Apache, free plan) over HTTPS; automated grader requires data-testid="lang-kk|lang-ru|lang-en", data-testid="menu", data-section markers, <html lang> switching, utf-8, viewport, meaningful title, alt text, no horizontal scroll at 375px, no http:// assets.

Review against four areas: (1) requirements (cite FR/NFR/AC IDs), (2) security (headers, .htaccess, mailto injection, XSS via i18n/textContent, external links), (3) accessibility (WCAG 2.1 AA: focus, ARIA, live regions, reduced motion, lang), (4) maintainability (duplication, dead code, naming, comments).

Output format — a numbered list of findings, each with:
- ID (R-01, R-02, ...)
- Area
- File and line(s)
- Finding (what is wrong and why, with evidence from the code)
- Suggested change (concrete)
- Severity (high / medium / low)
Give between 6 and 12 findings, most important first. Only report things you verified in the code; say "uncertain" if you are not sure. End with a one-paragraph overall assessment.
````

## Complete response

````text
Code review of tsis01/src (no files edited). Paths are relative to the repo root, `...\scratch-2026-12-03-9b1ab3\tsis01`.

The grader markers are all present: `lang-kk|ru|en`, `menu`, all 8 `data-section`, utf-8, viewport and titles. I found no `http://` in href/src. The only `http://` is the SVG `xmlns` in `src/favicon.svg:1`, which is a namespace and is never fetched. I ran a node check: the `kk`/`ru`/`en` key sets in `i18n.js` are identical, and every key used in the HTML exists.

**1. R-01 — Requirements / Accessibility**
- **File:** `src/js/app.js` 197–208; `src/index.html` 184, 192, 200
- **Finding:** Validation messages don't follow a language switch. `validate()` writes `errorEl.textContent = message` once. The error `<p>` elements have no `data-i18n`, so `setLanguage()` never updates them. Example: submit an empty form in KK, then press EN. The labels change to English but the errors stay in Kazakh until the next submit. This breaks AC-10/FR-13 ("in the current language") and AC-01 ("all visible text").
- **Suggested change:** When an error is shown, also set `errorEl.dataset.i18n = "form.errorName"` (etc.). Remove the attribute when the error is cleared. The existing loop in `setLanguage` then re-translates it. Or re-run `validate()` from `setLanguage` for fields that already have `aria-invalid`.
- **Severity:** medium

**2. R-02 — Security**
- **File:** `src/.htaccess` 1–4
- **Finding:** The file only sets the 404 page and an HTTPS redirect. It sends no security headers: no `Strict-Transport-Security`, `X-Content-Type-Options: nosniff`, `Content-Security-Policy`, `Referrer-Policy` or `frame-ancestors`/`X-Frame-Options`. Without HSTS the first request can still go over plain HTTP (NFR-04). The site has no inline scripts or styles, so a strict CSP would cost almost nothing.
- **Suggested change:** Add an `<IfModule mod_headers.c>` block with:
  - `Header always set Strict-Transport-Security "max-age=31536000"`
  - `X-Content-Type-Options nosniff`
  - `Referrer-Policy strict-origin-when-cross-origin`
  - `Content-Security-Policy "default-src 'self'; img-src 'self' data:; form-action 'self'; frame-ancestors 'none'; base-uri 'self'"`
  - and `AddDefaultCharset UTF-8` for NFR-08
- **Uncertain:** I don't know whether the InfinityFree free plan applies `mod_headers` or sees `%{HTTPS}` correctly behind its proxy. Check the live response headers, and test the redirect for loops.
- **Severity:** medium

**3. R-03 — Accessibility**
- **File:** `src/css/styles.css` 459–468 (`--color-border: #d5dbde`, line 11)
- **Finding:** The input and textarea borders are `#d5dbde` on a white surface. That is about 1.4:1, below the 3:1 non-text contrast WCAG 1.4.11 asks for to identify a form control. Lighthouse and axe often flag this, which puts the NFR-02 (≥90 score) target at risk.
- **Suggested change:** Use a darker border for form controls only, such as `#6b7280` (about 4.8:1) in light mode, through a new `--color-input-border` variable.
- **Severity:** medium

**4. R-04 — Accessibility**
- **File:** `src/js/app.js` 115–117, 134–138
- **Finding:** Pressing Escape, or crossing the 768 px breakpoint, closes the menu, but focus is never moved back to the menu button. If focus was on a nav link, that link becomes `display:none` and keyboard focus drops to `<body>` (WCAG 2.4.3 Focus Order). Opening the menu also doesn't move focus into it.
- **Suggested change:** In the Escape handler, call `this.close(); this.button.focus();` when `this.nav.contains(document.activeElement)`. Optionally focus the first link in `open()` when the menu was opened by keyboard.
- **Severity:** medium

**5. R-05 — Accessibility**
- **File:** `src/index.html` 184, 192, 200; `src/js/app.js` 214–215
- **Finding:** Each error `<p>` has `role="alert"`, and `validate()` also focuses the first invalid field. With all three fields invalid, screen readers announce up to three alerts at once. The focused field then reads its error again through `aria-describedby`, so the same message is heard twice.
- **Suggested change:** Remove `role="alert"` from the per-field errors and keep `aria-describedby` plus focus on the first invalid field. If a live announcement is wanted, add one polite summary region, e.g. `<p aria-live="polite" class="visually-hidden">`.
- **Severity:** low–medium

**6. R-06 — Accessibility**
- **File:** `src/index.html` 32–34; `src/404.html` 32–34
- **Finding:** The language buttons' accessible names are only "KK", "RU", "EN", read letter by letter. Nothing says what they switch to, and they have no `lang` attribute.
- **Suggested change:**
  - Add `aria-label="Қазақша"` with `lang="kk"`, `aria-label="Русский"` with `lang="ru"`, and `aria-label="English"` with `lang="en"`. Keep the visible codes.
  - Each name stays in its own language, so these labels need no translation.
- **Severity:** low–medium

**7. R-07 — Requirements / Privacy**
- **File:** `src/js/app.js` 16, 77–81
- **Finding:** `init()` calls `setLanguage(detectLanguage())`, and `setLanguage()` always runs `localStorage.setItem("lang", code)`. So the auto-detected browser language is saved on the very first visit, before the visitor chooses anything. If they later change their browser language, the site ignores it. FR-14/US-08 and the privacy text (`i18n.js` `privacy.text`: "only the selected language is stored") describe a language the visitor chose.
- **Suggested change:** Add a parameter, `setLanguage(code, { persist })`. Pass `persist: true` only from the button click handler.
- **Severity:** low

**8. R-08 — Maintainability**
- **File:** `src/js/i18n.js` 3; `src/js/app.js` 44–47, 64–67; `docs/03_design.md` 63–64
- **Finding:** The header comment says "missing keys fall back to Kazakh", but there is no fallback. A missing key silently keeps the previous language's text. A missing title key would set `document.title` to the string "undefined", and the meta description would become "undefined" too. The design doc also promises "a small check in development warns if a key is missing", but there is no such code: no `console.warn` anywhere.
- **Suggested change:** Add a `t(key)` helper: `dict[key] ?? I18N.kk[key] ?? key`, with `console.warn` in the fallback branch. Use it everywhere, or correct the comment and the doc.
- **Severity:** low

**9. R-09 — Maintainability**
- **File:** `src/js/app.js` 144, 163, 172
- **Finding:** The current-dictionary lookup is repeated three times with different behaviour. Lines 144 and 172 fall back with `|| I18N.kk`; line 163 (the mailto subject) has no fallback and would throw a TypeError. Line 163 also reuses the field label `form.message` as the e-mail subject prefix, mixing a label key with a different purpose.
- **Suggested change:** Keep the current code in the `LanguageSwitcher` instance, or add one `currentDict()` helper, and pass it to `MobileMenu` and `ContactForm`. Add a dedicated `form.subject` key in all three languages.
- **Severity:** low

**10. R-10 — Security / Requirements**
- **File:** `src/js/app.js` 162–166; `src/index.html` 180, 196
- **Finding:** The mailto is built safely. `encodeURIComponent` is applied to the subject and body, and the recipient is a constant, so there is no header or parameter injection (e.g. `&cc=`); this is good. But there is no length limit. A long message can exceed mailto URL limits (about 2,000 characters in some Windows and mail clients), and AC-11 then fails silently.
- **Suggested change:** Add `maxlength` to the name (e.g. 100) and the message (e.g. 1500), and check the length in `validate()` with a translated error. Optionally show the 10-character minimum as a hint before submit (WCAG 3.3.2).
- **Severity:** low

**11. R-11 — Maintainability**
- **File:** `src/css/styles.css` 547–548, 102–116
- **Finding:** `html { scroll-behavior: auto; }` inside the reduced-motion block is dead code, because `scroll-behavior: smooth` is never set anywhere. NFR-05 says "no unused code". Separately, the skip-link `transition` is not turned off under reduced motion, an inconsistency with FR-15 (the effect itself is trivial).
- **Suggested change:** Delete the dead rule. Add `.skip-link { transition: none; }` inside the `prefers-reduced-motion` block.
- **Severity:** low

**12. R-12 — Accessibility**
- **File:** `src/index.html` 135, 142, 149, 172
- **Finding:** There are three project links with the identical name "GitHub". Each opens a new tab (`target="_blank"`) with no indication. In a screen reader's links list they can't be told apart. WCAG 2.4.4 is met through the surrounding context, but 2.4.9 and usability suffer.
- **Suggested change:** Add a visually hidden, translated suffix such as "KinoTap — GitHub (opens in a new tab)" through a `data-i18n` key. Or drop `target="_blank"`. `rel="noopener"` is present and sufficient.
- **Severity:** low

**Overall assessment:** The code is solid for a static personal site and meets the hard requirements. The HTML is semantic and has landmarks, a skip link and `aria-labelledby` sections. There is one mobile-first stylesheet with custom properties and a single 768 px breakpoint. Translations live in one dictionary and are applied only through `textContent`/`setAttribute` from static data, so the i18n path has no XSS risk. Touch targets are 44 px, the header fits at 375 px, the scroll position is kept on a language switch (AC-02), and reduced motion is respected for the reveal animation. The most important fixes are:
- error messages that stay in the old language after a switch (R-01, a real AC-10/AC-01 gap);
- the missing security headers and HSTS in `.htaccess` (R-02, needs a check on the live host);
- input border contrast and menu focus handling (R-03, R-04), the likeliest WCAG AA findings in an audit.

The rest are small duplication and documentation-accuracy cleanups that make the code easier to maintain.
````

## Output used

Decisions for all 12 findings are in `docs/05_ai_review.md` (9 accepted, 2 corrected, 1 rejected).

## Problems found

- R-02 suggested HSTS without knowing whether HTTPS works on the free host; HSTS on a broken
  certificate would block visitors for a year. Adopted without HSTS.
- R-10 suggested a "too long" error message that could never be shown, because `maxlength` already
  stops the input. Only `maxlength` adopted.
- R-12 was style rather than a defect (WCAG 2.4.4 is met in context). Rejected.
- The reviewer did not check the git history or the linked repositories (my own scan found D-07, D-08).

## Changes made

Commit `4cd3415`.

## Verification sources

R-01 was reproduced in the browser before fixing; every accepted finding has a retest (T-22…T-27).
