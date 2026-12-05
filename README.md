# TSIS #01 personal website

Trilingual (Kazakh, Russian, English) personal website built through a documented
vibe-coding workflow for the KBTU Software Engineering course, TSIS #01.

## Student

- Name: Amanbek Yerassyl
- Student ID: 24B031639
- Group: Thu, 14 - 17
- Major: Information Systems, KBTU, 3rd year

## Links

- Website: _added after deployment, see `docs/06_deployment.md`_
- Repository: https://github.com/Yerasssyl7/tsis01-24B031639
- Vibe-coding platform: Bolt.new (first version), then Claude Code for fixes and documentation
- Release tag: `v1.0`

## Scope

One static page (`src/index.html`) with eight sections (`intro`, `education`, `subjects`,
`activities`, `projects`, `plans`, `contact`, `privacy`), a trilingual `404.html`, a language
switcher on every page, a responsive layout with a mobile menu and a `mailto:` contact form.
No backend, no database, no login, no trackers. Full requirements: `docs/01_requirements.md`
and `docs/requirements.csv`.

## How to run

The site is plain HTML, CSS and JavaScript with no build step.

```powershell
python -m http.server 8765 --directory src
```

Open http://localhost:8765. (Opening `src/index.html` directly from disk also works, except
the absolute paths used by `404.html`.)

Deploy: upload the **contents** of `src/` (including `.htaccess`) into `htdocs` on InfinityFree
through the File Manager or FTP. Steps and evidence: `docs/06_deployment.md`.

## Repository map

| Path | Purpose |
| --- | --- |
| `src/` | Website files exactly as uploaded to `htdocs` |
| `src/js/i18n.js` | All translations (kk, ru, en), identical keys |
| `src/js/app.js` | LanguageSwitcher, MobileMenu, ContactForm, RevealAnimation |
| `docs/01_requirements.md`, `docs/requirements.csv` | T1: requirements, backlog, iterations |
| `docs/02_content_privacy.md` | T2: content inventory, privacy classification, risks |
| `docs/03_design.md`, `docs/diagrams/` | T3: architecture, decisions, UML, sitemap, wireframes |
| `docs/04_testing.md`, `docs/tests.csv` | T6: automated, manual and security testing |
| `docs/05_ai_review.md` | T7: agentic code review and decisions |
| `docs/06_deployment.md` | T8: launch evidence |
| `docs/07_reflection.md` | Reflection (400–600 words) |
| `docs/08_checkpoints.md` | Teacher supervision checkpoints |
| `docs/evidence/` | Initial prompt, first Bolt.new output, test logs, screenshots |
| `ai/` | Recorded AI exchanges |
| `submission/` | Final submission files |
| `tools/` | Scripts that check the site and build the PDFs and the presentation |

> This repository is public. Never commit passwords, tokens, test logins or private data.
> Every hosting platform and public URL used in this project must work over HTTPS.
