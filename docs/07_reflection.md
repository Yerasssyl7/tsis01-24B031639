# Reflection (400-600 words)

> Draft written with Claude Code from the project records on 2026-12-05. To be read, corrected and
> finished by me after deployment (the launch part is still open).

## From first prompt to launch

I started by giving Claude Code the assignment, the submission guide and the template and asking it to
split the work into phases. That plan turned into my backlog and two iterations. Before any code I
wrote down requirements, content and design: which facts about me are public, which are omitted (phone,
address, grades, my personal Gmail), and how the language switch should work. Because of this, the
prompt for Bolt.new could be a single message with all facts and constraints, which mattered on a free
plan with very few tokens.

Bolt.new produced plain HTML, CSS and JavaScript as I asked, with all eight sections and the grader
markers. It also said the site was ready. It was not: the KK, RU and EN buttons had no click handler,
so the main feature of the site did nothing. Reading the code did not reveal this; opening the page
in a browser did. Bolt also wrote things I never said ("I mastered OOP", plans to "take part in big
projects") and made Kazakh mistakes that a native speaker sees at once. I removed every claim I could
not back up.

## What I verified

I recorded 28 test runs in `docs/tests.csv`, including the five that failed. Two failures were in the
site (the page jumped 48 px when the language changed, and an accessibility label pointed to a missing
element) and were fixed and retested. Two were security findings outside the site code: my personal
Gmail address is visible in the commit metadata of this public repository, and my KinoTap course
project has a database file and a Django development key committed to GitHub. I would not have
looked there without the privacy rules of this assignment.

I also asked a separate AI agent to review the code without editing it. It found real problems, for
example form errors that stayed in the old language after switching. I did not accept everything: I
left out HSTS until HTTPS on the free host is proven, and I rejected a change to the GitHub link names
that was style, not a defect. Every accepted change has a retest. A small static checker
(`tools/check_site.py`) now runs 46 checks in one command.

The main lesson: AI output is a first draft. It looks finished and confident even when the core
feature is broken, so every claim needs a test I can point to.

## Remaining limitations

- Tested in Chromium and Edge on Windows and on two iPhones (Chrome); desktop Firefox is still to do.
- Only one outside person tested the site, in a short session, and reported no problems; a larger
  test would probably find more.
- The contact form depends on the visitor having a mail app.
- The Gmail address in the commit history and the KinoTap secrets still need my decision and action.
- On InfinityFree the free subdomain gets the host's own certificate (no custom SSL), and the host
  shows a JavaScript bot check to clients like `curl`, so the live checks had to run in a browser.

## Next improvement

First, clean the KinoTap repository and switch my Git e-mail to the GitHub no-reply address. For
the site, I would add real project screenshots with alt text in three languages and a short
"what I learned" line for each project, because that is what a reader actually wants to know.
