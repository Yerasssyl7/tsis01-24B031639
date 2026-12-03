# Requirements baseline

Status: draft for Checkpoint #01 (requirements approval). Machine-readable IDs live in
[`requirements.csv`](requirements.csv); this file explains the context behind them.

## Target audience

| Audience | What they need from the site |
| --- | --- |
| KBTU teachers and course staff | Check the required content, languages, and engineering evidence quickly |
| Potential internship employers / recruiters | Understand my major, skills and projects in under a minute, find a professional contact |
| Fellow students and project teammates | See my interests and projects, find a way to collaborate |
| Family and friends in Kazakhstan | Read about me in Kazakh or Russian on a phone |

## User goals

1. Read the site in their preferred language (Kazakh, Russian or English) and switch at any time.
2. Learn who I am in one screen: name, KBTU major, short introduction.
3. See my education path: KBTU, major, previous high school.
4. Review completed subjects and project evidence with honest descriptions.
5. Learn about hobbies, achievements, extracurricular activities and future plans.
6. Contact me without me exposing a phone number or home address.
7. Use the site comfortably on a phone (375 px) as well as on a desktop.

## Scope

In scope:

- A static personal website (HTML, CSS, vanilla JavaScript) published on InfinityFree over HTTPS.
- Sections: `intro`, `education`, `subjects`, `activities`, `projects`, `plans`, `contact`, `privacy`.
- Full Kazakh, Russian and English content, including navigation, buttons, validation messages and page metadata.
- A language selector on every main page (`data-testid="lang-kk|lang-ru|lang-en"`) that also updates `<html lang>`.
- Responsive layout (mobile menu marked `data-testid="menu"`) and accessible navigation.
- A contact form with client-side validation that does not reveal private data.
- Light animations that respect `prefers-reduced-motion`.
- Engineering evidence in `docs/`, `ai/` and `submission/` as required by the TSIS #01 guide.

## Constraints

| ID | Constraint |
| --- | --- |
| C-01 | Hosting: InfinityFree free plan and free subdomain only; nothing purchased. |
| C-02 | Vibe-coding platform: free tier only, limited tokens, so prompts must carry full context. |
| C-03 | Deadline: 6 December 2026, 23:59 (UTC+5). |
| C-04 | Repository is public from the start: no secrets, credentials or private data in any commit. |
| C-05 | All URLs and assets must use HTTPS; no `http://` resources. |
| C-06 | Automated grader requires the `data-testid` and `data-section` markers listed in the guide. |
| C-07 | Individual work; the design must be original. |
| C-08 | InfinityFree restricts PHP `mail()` and outbound connections, so the site must not depend on server-side mail. |

## Risks

| ID | Risk | Likelihood | Impact | Mitigation |
| --- | --- | --- | --- | --- |
| RK-01 | Machine translation produces wrong or unnatural Kazakh text | High | High | Translate with AI as a draft, then review every string myself; ask a Kazakh speaker to check |
| RK-02 | Accidentally publishing private data (phone, address, grades) | Medium | High | Content classification in `02_content_privacy.md`; review diffs before each commit |
| RK-03 | AI-generated content contains fabricated achievements or claims | Medium | High | Replace all generated biography text with my own verified facts |
| RK-04 | InfinityFree downtime or slow propagation near the deadline | Medium | High | Deploy a first version early (iteration 1), keep source in Git as backup |
| RK-05 | Vibe-platform free tokens run out | Medium | Medium | Continue in a local editor with an AI assistant; keep everything in Git |
| RK-06 | Mixed-content (`http://`) or missing assets after upload | Medium | Medium | Use relative paths and self-hosted assets; test on the hosted URL |
| RK-07 | Layout overflow on 375 px screens | Medium | Medium | Mobile-first CSS; test in device emulation and a real phone |
| RK-08 | Similarity with another student's site | Low | High | Own content, own visual style, own structure decisions documented in `03_design.md` |

## Exclusions

- No authentication / login area (`has_auth: false`), therefore no private photos or restricted content.
- No database, CMS or server-side code that stores visitor data.
- No paid custom domain, paid hosting or paid AI subscription.
- No grades, transcripts, certificates' scans, ID numbers, phone number or home address.
- No blog or comment system.
- No analytics or third-party trackers.

## Backlog and iterations

Priority uses MoSCoW: **Must**, **Should**, **Could**. Story points are rough effort estimates (1 = under an hour).

| Rank | Item | Linked IDs | Priority | Points | Iteration |
| --- | --- | --- | --- | --- | --- |
| 1 | Page skeleton with all eight `data-section` blocks and semantic HTML | FR-01, FR-02, NFR-05 | Must | 2 | 1 |
| 2 | Language switcher (kk/ru/en) updating text, `<html lang>` and `<title>` | FR-03, FR-04, US-01, US-02 | Must | 3 | 1 |
| 3 | Real content for intro, education, subjects, activities, projects, plans | FR-05..FR-09, US-03, US-04 | Must | 3 | 1 |
| 4 | Responsive layout and mobile menu | FR-10, NFR-01, US-05 | Must | 2 | 1 |
| 5 | Contact links and privacy statement | FR-11, FR-12, NFR-07, US-06 | Must | 2 | 1 |
| 6 | First deployment to InfinityFree over HTTPS, check Kazakh characters | NFR-04, NFR-08 | Must | 1 | 1 |
| 7 | Contact form with localized validation messages | FR-13, US-07 | Should | 2 | 2 |
| 8 | Remember selected language between visits | FR-14, US-08 | Should | 1 | 2 |
| 9 | Accessibility and usability pass: skip link, focus styles, contrast, alt text | NFR-02, NFR-03 | Must | 2 | 2 |
| 10 | Performance pass: image compression, no blocking scripts | NFR-06 | Should | 1 | 2 |
| 11 | Subtle scroll animations respecting reduced motion | FR-15 | Could | 1 | 2 |
| 12 | Cross-browser check, review fixes, tag `v1.0`, redeploy | NFR-09 | Must | 1 | 2 |

**Iteration 1 (3–4 Dec 2026): minimum usable trilingual site.** Items 1–6. Goal: a deployed
version that meets every Must requirement except the accessibility pass, ready for Checkpoint #03.

**Iteration 2 (5–6 Dec 2026): quality and polish.** Items 7–12, plus fixes from testing (T6) and
the agentic review (T7).

### Changes after supervision checkpoints

Record here only what actually happened at each checkpoint (see `08_checkpoints.md`).

| Checkpoint | Date | Feedback received | Change made to backlog / requirements |
| --- | --- | --- | --- |
| #01 Requirements | | | |
| #02 Design | | | |
