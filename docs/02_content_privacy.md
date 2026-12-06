# Content, privacy and ethics

Status: draft. All facts below were supplied by me (the site owner) on 2026-12-03.
Items marked **TBD** are still being collected and must not be filled with generated text.

## Content inventory (kk, ru, en)

Every text item exists in all three languages. Translations are drafted with AI help and then
reviewed by me; status `reviewed` is set only after I have read the final text myself.

| Section (`data-section`) | Content item | Source of facts | kk | ru | en |
| --- | --- | --- | --- | --- | --- |
| intro | Name, one-line introduction (3rd-year Information Systems student at KBTU) | Me | draft | draft | draft |
| education | KBTU, Information Systems, 3rd year | Me | draft | draft | draft |
| education | Previous school: Bilim-Innovation Lyceum (BIL), Shymkent | Me | draft | draft | draft |
| subjects | Object-Oriented Programming (course project: WSP-style portal) | Me | draft | draft | draft |
| subjects | Web Development (course project: KinoTap) | Me | draft | draft | draft |
| subjects | Databases | Me | draft | draft | draft |
| subjects | Introduction to Machine Learning | Me | draft | draft | draft |
| activities | Hobbies: reading books, walking with music | Me | draft | draft | draft |
| activities | Extra skill: past personal experience with AutoCAD (stated as experience, not as certification) | Me | draft | draft | draft |
| activities | Achievements and extracurricular activities: I took part in hackathons but chose not to list them; the section shows only hobbies and skills, nothing is invented | Me | n/a | n/a | n/a |
| projects | KinoTap: movie catalogue website, Web Development course project; described honestly as a learning project | Me | draft | draft | draft |
| projects | WSP-style student portal: OOP course project, a student re-creation of the KBTU WSP portal, not affiliated with KBTU | Me | draft | draft | draft |
| projects | Ortaq: platform for renting items across Kazakhstan, in active development | Me | draft | draft | draft |
| projects | GitHub links: KinoTap `https://github.com/Yerasssyl7/Web-Dev-Project`, WSP analogue `https://github.com/Yerasssyl7/OOP-project`, Ortaq `https://github.com/Yerasssyl7/Ortaq` (scanned for secrets on 2026-12-05: KinoTap contains a committed SQLite database and a Django development key, see `docs/04_testing.md` D-08; the other two are clean) | Me | n/a | n/a | n/a |
| plans | Goal: work in the IT industry | Me | draft | draft | draft |
| contact | KBTU corporate e-mail, GitHub profile link | Me | draft | draft | draft |
| privacy | Short privacy statement | Me | draft | draft | draft |
| (all) | Navigation labels, buttons, form validation messages, page `<title>`, meta description | Me | draft | draft | draft |

### Non-text assets

| Asset | Used in | Source | Owner | License / permission |
| --- | --- | --- | --- | --- |
| Profile photo | intro | Not used: replaced by an "AY" initials monogram drawn in CSS (photo is not required by the assignment and omitting it lowers privacy risk) | Me | Own work |
| Icons (GitHub, e-mail) | contact | Inline SVG drawn for this site, or a free icon set listed in `LICENSES.md` | **TBD** | **TBD** |
| Web font | all | System font stack (no external font), unless a font is added to `LICENSES.md` | n/a | n/a |
| KBTU name | education | Text mention only; KBTU logo is **not** used | KBTU | Name used factually, no logo |

No certificates, diplomas or third-party photos are published.

## Public / private / omitted

| Personal detail | Classification | Reason |
| --- | --- | --- |
| Full name (Amanbek Yerassyl) | public | Required to identify the site owner |
| University, major, year of study | public | Required content |
| Previous school and city | public | Required content; city only, no address |
| Hobbies | public | Required content, low risk |
| Project names and short descriptions | public | Required content |
| Project source links | public only if repository contains no secrets or other students' work | Scanned 2026-12-05 (T-20). KinoTap failed: owner must clean it (D-08). |
| KBTU corporate e-mail | public | Professional contact, tied to the university |
| Personal Gmail address | omitted from the site | Not needed; but it appears in this repository's commit metadata, see `docs/04_testing.md` D-07 |
| Phone number | omitted | Forbidden by the assignment |
| Home address | omitted | Forbidden by the assignment |
| Grades, GPA, transcripts | omitted | Forbidden by the assignment |
| Student ID number | omitted from the site | Appears only in the repository name and submission form, as required by the course |
| Date of birth, age | omitted | Not needed |
| Photos of other people | omitted | No consent collected; not needed |
| Private photos | omitted | Site has no authenticated area |

## Permissions

- No information or photos about other people are published, so no third-party consent is needed.
- If a group project (KinoTap or the WSP analogue) is presented, only my own contribution is
  described, and teammates are not named without their permission.

## Risk assessment: oversharing, copyright, false claims, bias, account security

| Risk | Example | Likelihood | Mitigation |
| --- | --- | --- | --- |
| Oversharing | Personal Gmail or phone accidentally added in a later edit | Medium | Classification table above; check `git diff` before each commit; search the repo for `@gmail` and digits patterns before tagging `v1.0` |
| Copyright | Using a movie poster in KinoTap screenshots or the KBTU logo | Medium | Screenshots without copyrighted posters; no KBTU logo; every reused asset listed in `LICENSES.md` |
| False claims | AI-generated text inventing achievements, skills or job titles | High | Only facts from this document are used; generated biography text is replaced or verified line by line |
| Bias in generated text | AI translation using unnatural or stereotyped phrasing, especially in Kazakh | Medium | I review all three languages myself; Kazakh text is read by a native speaker during user testing |
| Misleading project description | Calling the WSP analogue an official KBTU product, or presenting KinoTap or the unfinished Ortaq as complete products | Medium | Describe it explicitly as a student project that imitates the WSP portal, not affiliated with KBTU |
| Account security | Hosting, GitHub or e-mail accounts compromised; credentials committed | Low | Strong unique passwords and 2FA on GitHub; no credentials in the repository; FTP password kept only in the password manager |

## Contact method

- Primary: KBTU corporate e-mail shown as a `mailto:` link.
- Secondary: GitHub profile link.
- Optional contact form (FR-13) opens the visitor's own mail client with a pre-filled message;
  the site stores no visitor data and sends nothing from the server.
- The privacy section states that the site collects no personal data, uses no cookies or
  trackers, and stores only the chosen language in the visitor's browser (`localStorage`).
