# Testing, security and quality

All test runs are listed in `docs/tests.csv` (35 runs, 30 PASS, 5 FAIL). Details and raw numbers:
`docs/evidence/test-run-2026-12-05.md`. Every acceptance criterion AC-01…AC-12 is covered at least once.

## Requirements traceability

Every acceptance criterion, the story and requirement it comes from, the tests that checked it and the final result.
Generated from `docs/requirements.csv` and `docs/tests.csv`.

| AC | User story | Requirement | Design / code | Tests (result) | Final |
| --- | --- | --- | --- | --- | --- |
| AC-01 | US-01 | FR-03 | `app.js` LanguageSwitcher, `i18n.js` | T-01 FAIL, T-02 PASS, T-28 PASS, T-29 PASS (live) | PASS |
| AC-02 | US-01 | FR-03 | `app.js` findTopSection | T-03 FAIL, T-04 PASS | PASS |
| AC-03 | US-02 | FR-04 | `app.js` setLanguage (lang, title) | T-05 PASS | PASS |
| AC-04 | US-03 | FR-05 | `index.html` #education | T-06 PASS | PASS |
| AC-05 | US-04 | FR-08 | `index.html` #subjects | T-07 PASS | PASS |
| AC-06 | US-04 | FR-08 | `index.html` #projects | T-08 PASS | PASS |
| AC-07 | US-05 | FR-10 | `styles.css` mobile-first, 768 px | T-09 PASS, T-35 PASS (live), T-34 PASS, T-36 PASS (real phones) | PASS |
| AC-08 | US-05 | FR-10 | `app.js` MobileMenu | T-10 PASS, T-23 PASS, T-35 PASS (live) | PASS |
| AC-09 | US-06 | FR-11 | `index.html` #contact | T-11 PASS | PASS |
| AC-10 | US-07 | FR-13 | `app.js` ContactForm.validate | T-12 PASS, T-13 PASS, T-22 PASS | PASS |
| AC-11 | US-07 | FR-13 | `app.js` ContactForm mailto | T-27 PASS, T-34 PASS, T-36 PASS | PASS |
| AC-12 | US-08 | FR-14 | `app.js` detectLanguage, localStorage | T-14 PASS, T-25 PASS | PASS |

FAIL results are kept: each was fixed and retested (T-01→T-02, T-03→T-04). The deployed site
(https://24b031639.freedev.app) was checked on 2026-12-06: T-29, T-30, T-31, T-33, T-35, and on two real iPhones: T-34 (another
person), T-36 (me). Still open: T-32 (desktop Firefox).

## Automated checks

| Check | Command | Result (2026-12-05) |
| --- | --- | --- |
| Static site checks: i18n key parity, Kazakh letters, charset, viewport, title, description, one `data-testid` of each kind, all 8 `data-section`, `alt` on images, no `http://` assets, `rel="noopener"`, referenced files exist, no phone/Gmail/secret patterns | `python -I tools/check_site.py src` | 46/46 PASS |
| JavaScript syntax | `node --check src/js/app.js` | OK |
| Browser checks (scripted in the console of the built-in Chromium browser): language switching, scroll drift, form validation, mailto URL, 375 px overflow, menu, focus, contrast | see the test log | T-02…T-27 |
| Second browser: headless Microsoft Edge 158 driven over the DevTools protocol, 11 checks | `node tools/edge_test.mjs <msedge.exe> docs/evidence` | 11/11 PASS (T-28), `docs/evidence/edge-test-2026-12-06.json` |

`tools/check_site.py` has no dependencies so anyone can run it; it exits with code 1 on failure.

Checks on the live host (T-29…T-31, T-35) were scripted in the built-in Chromium browser, because the
free host answers `curl` and other clients without JavaScript with a bot check instead of the page.
Lighthouse ran through PageSpeed Insights on the live URL (T-33, mobile: performance 99, accessibility 100,
best practices 100, SEO 100). **Not run yet**: the W3C validator. These are listed under *Pending*.

## Manual user testing

One session with another person on 2026-12-06, on his own phone, using the live URL. Tasks:

1. Switch to your preferred language and find which university I study at.
2. Open one project on GitHub.
3. Send me a message through the form (check that your mail app opens with the text filled in).
4. Rotate the phone / use the menu to reach "Plans".

| Date | Tester | Device and browser | Result | Remarks | Changes |
| --- | --- | --- | --- | --- | --- |
| 2026-12-06 | Dimash (friend) | iPhone 16, Google Chrome | All four tasks done; on Send the mail app opened with the text filled in | None | None needed (T-34) |
| 2026-12-06 | Me (owner) | iPhone 15 Pro, Google Chrome | All four tasks done; mail app opened with the text | — | — (T-36) |

Limits of this test: one outside tester, short session, and his result was passed on to me orally,
not observed by a recorder. Chrome on iOS uses Apple's WebKit engine, so this also covers the Safari
engine on a phone; desktop Firefox is still not tested (T-32).

## Defects and corrections

| ID | Defect | Found by | Fix | Test |
| --- | --- | --- | --- | --- |
| D-01 | Bolt.new: language buttons had no click handler, so the main feature did not work although Bolt reported the site as complete | Browser test | Listeners added in `LanguageSwitcher.init()` (`6bb6f81`) | T-01 → T-02 |
| D-02 | Bolt.new: duplicate language buttons in the intro, `bolt.new` og/twitter preview image, inline favicon | Code reading | Removed / moved to `favicon.svg` (`6bb6f81`) | T-18 |
| D-03 | Bolt.new: 404 page used relative paths (broken styles on `/a/b`) and the home page title | Code reading | Absolute paths, `data-meta-prefix`, own title keys (`6bb6f81`) | T-17 |
| D-04 | Bolt.new: Kazakh errors ("студентыным", "Сергілістер", "Ұяшық") and invented claims ("I mastered…") | Reading the text | Rewritten with my real facts (`6bb6f81`) | T-06 |
| D-05 | Page jumped 48 px when switching language (AC-02) | Browser test | Keep the top section in place (`e9e406f`) | T-03 → T-04 |
| D-06 | `aria-labelledby="intro-title"` pointed to a missing id | Accessibility check | `id` added to `<h1>` (`e9e406f`) | T-15 → T-16 |
| D-07 | Personal Gmail address visible as commit author e-mail in this public repository | History scan | **Pending owner decision.** Future commits should use the GitHub no-reply address; removing it from past commits needs a history rewrite, which I have not approved yet | T-19 |
| D-08 | Linked KinoTap repository contains `db.sqlite3` (one user with a password hash) and a Django development `SECRET_KEY`, `DEBUG = True` | Scan of linked repositories | **Pending owner action** in that repository: delete the database and move the key to an environment variable (and remove both from its history), change that password if reused. The link is kept because the project is real; the risk is written here honestly | T-20 |
| D-09…D-19 | Findings R-01…R-11 of the agentic review (errors not re-translated, focus loss, contrast, missing fallback, …) | AI review | See `docs/05_ai_review.md` (`4cd3415`) | T-22…T-27 |

## HTTPS, input validation, secrets, authentication, failure handling, backup

- **HTTPS:** InfinityFree free SSL on the subdomain; `.htaccess` redirects HTTP to HTTPS with 301. All
  links and assets are relative or `https://` (checked by `check_site.py`). HSTS is deliberately not
  enabled until HTTPS on the host is verified (review R-02).
- **Security headers:** `X-Content-Type-Options: nosniff`, `Referrer-Policy`, a strict
  `Content-Security-Policy` (`default-src 'self'`, `frame-ancestors 'none'`). The site has no inline
  scripts or styles, so the CSP costs nothing. Confirmed on the live host: all three are sent (T-31).
- **Input validation:** the only input is the contact form. Name required (max 100), e-mail optional
  but must look like an address, message 10–1500 characters. Errors are shown next to the field in
  the current language, with `aria-invalid` and focus. Values are only put into a `mailto:` URL with
  `encodeURIComponent`, so `&`, `=` and line breaks cannot add mail headers (T-27). Translations are
  written with `textContent`, never `innerHTML`, so there is no XSS path.
- **Secrets:** the site has no server code, database, API keys or passwords. `check_site.py` searches
  `src/` for secret patterns; the git history was scanned (T-19). Problems found outside the site:
  D-07 and D-08.
- **Authentication:** none. The site has no login and no test account, so "Test login" in the
  submission form is "not required".
- **Personal data:** no phone, address, photo, grades or documents. Only the university e-mail and
  GitHub are public (`docs/02_content_privacy.md`). No cookies, analytics or third-party requests;
  only the chosen language is stored in `localStorage`.
- **Failure handling:** custom translated 404 page; if `localStorage` is blocked, the site still works
  and just forgets the language; if JavaScript is off, the Kazakh text is already in the HTML; a
  missing translation key falls back to Kazakh and logs a warning instead of showing "undefined".
- **Backup:** the full source is in GitHub; the deployed files are exactly `src/`, so the site can be
  rebuilt from any commit or the `v1.0` tag in minutes. A copy of the upload archive is kept locally.

## Pending

| ID | Test | Why pending |
| --- | --- | --- |
| T-32 | Desktop Firefox and Safari | Not installed on the test computer (Edge passed, T-28; iOS WebKit covered by T-34, T-36) |
