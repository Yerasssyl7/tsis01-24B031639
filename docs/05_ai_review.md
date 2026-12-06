# AI workflow and agentic review

## How AI was used

| Stage | Tool | What it did | Record |
| --- | --- | --- | --- |
| Planning | Claude Code (Opus 5.5) | Split TSIS #01 into phases T1–T8 | `ai/exchange-01.md` |
| Requirements, content, design | Claude Code | Drafted `docs/01–03` from my answers; I supplied all facts | `docs/01_requirements.md`, `docs/02_content_privacy.md`, `docs/03_design.md` |
| Implementation (prompt) | Claude Code | Wrote the single Bolt.new prompt from the docs | `ai/exchange-02.md`, `docs/evidence/initial-prompt.md` |
| Implementation (code) | Bolt.new (free plan) | Generated the first version of the site | `ai/exchange-07.md`, `docs/evidence/first-output/` |
| Debugging | Claude Code | Found and fixed defects in Bolt's output | `ai/exchange-04.md`, commit `6bb6f81` |
| Testing | Claude Code + built-in Chromium browser | Ran browser and static tests, recorded failures | `ai/exchange-03.md`, `docs/tests.csv` |
| Review | Claude Code sub-agent (Opus 5.5) | Independent code review, no edit rights | `ai/exchange-06.md` |
| Refactoring | Claude Code | Applied review findings, added `t()` helper | `ai/exchange-05.md`, commit `4cd3415` |

AI output was never accepted without a check: every change was re-tested (`docs/tests.csv` T-22…T-26)
and `tools/check_site.py` was re-run (46/46).

## Context given to the agent

The reviewer was a separate Claude Code sub-agent started on 2026-12-05 with read-only instructions
("do NOT edit any files"). It was told to read `docs/requirements.csv`, `docs/03_design.md` and
`AGENTS.md` first, then all files in `src/`, and to review four areas: requirements (with IDs), security,
accessibility (WCAG 2.1 AA) and maintainability. It had to cite file and line numbers, mark uncertain
findings, and give 6–12 findings. The exact prompt and full response are in `ai/exchange-06.md`.

## Review findings

| ID | Suggestion | Decision | Reason | Evidence (commit, file, test) |
| --- | --- | --- | --- | --- |
| R-01 | Form error messages stay in the old language after a language switch; give visible errors a `data-i18n` key | Accepted | Real gap against AC-10 and AC-01, reproduced in the browser before fixing | `4cd3415`, `src/js/app.js` `validate()`; T-22 |
| R-02 | Add HSTS, nosniff, Referrer-Policy, CSP and charset in `.htaccess` | Corrected | Added nosniff, Referrer-Policy, CSP, `AddDefaultCharset` inside `<IfModule mod_headers.c>`. **HSTS left out**: the free subdomain's HTTPS is not yet verified, and HSTS on a broken certificate would lock visitors out for a year | `4cd3415`, `src/.htaccess`; to be checked on the live host (T-31) |
| R-03 | Input borders `#d5dbde` are 1.4:1, below WCAG 1.4.11 (3:1) | Accepted | Measured: new `--color-input-border` gives 4.83:1 (light) and 5.16:1 (dark) | `4cd3415`, `src/css/styles.css`; T-24 |
| R-04 | Escape closes the menu but focus drops to `<body>` | Accepted | Keyboard users lose their place (WCAG 2.4.3) | `4cd3415`, `src/js/app.js` `MobileMenu`; T-23 |
| R-05 | Three `role="alert"` errors plus focus announce messages twice | Accepted | Focus + `aria-describedby` already announce the first error | `4cd3415`, `src/index.html` |
| R-06 | Language buttons are named only "KK/RU/EN" | Accepted | Added `aria-label` in each language's own name and `lang` attribute; visible codes kept for the grader | `4cd3415`, `src/index.html`, `src/404.html`; T-24 |
| R-07 | Auto-detected language is saved before the visitor chooses | Accepted | Contradicted FR-14 and the privacy text ("only the selected language is stored") | `4cd3415`, `src/js/app.js`; T-25 |
| R-08 | Comment promises a Kazakh fallback that does not exist; missing title key would show "undefined" | Accepted | Added `t(key)` with fallback and `console.warn` | `4cd3415`, `src/js/app.js`, `src/js/i18n.js`; T-26 |
| R-09 | Dictionary lookup repeated 3 times; mailto subject reuses the `form.message` label and could throw | Accepted | All lookups go through `t()`; new key `form.subject` in kk/ru/en | `4cd3415` |
| R-10 | No length limit; long mailto URLs can fail | Corrected | Added `maxlength` (name 100, message 1500) only. A separate translated "too long" error was not added: `maxlength` already stops longer input, so the error could never appear | `4cd3415`, `src/index.html` |
| R-11 | Dead `scroll-behavior` rule; skip-link transition not disabled for reduced motion | Accepted | NFR-05 asks for no unused code | `4cd3415`, `src/css/styles.css` |
| R-12 | Three links all named "GitHub" and open new tabs without notice | Rejected | Each link sits inside its project card under the project heading, so WCAG 2.4.4 (link purpose in context) is met, as the reviewer also noted. Adding three more translated strings to every language was not worth it for a three-link list | — |

Summary: 9 accepted, 2 corrected, 1 rejected.

## What the review missed (my own check)

The reviewer did not look at the repository history or the linked project repositories. My own scan
found the personal Gmail address in commit author metadata (T-19) and a committed SQLite database and
Django development key in the KinoTap repository (T-20). See `docs/04_testing.md`.
