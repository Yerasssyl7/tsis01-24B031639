# Deployment and launch

> Status on 2026-12-06: the site is **live** at https://24b031639.freedev.app. Deployed and checked on
> 2026-12-06. Items still marked _pending_ have not happened yet.

## Hosting platforms (all must use HTTPS)

| Part | Platform | Plan | HTTPS |
| --- | --- | --- | --- |
| Website (static files) | InfinityFree, Apache `htdocs` | Free, free subdomain (nothing bought) | Free SSL certificate issued in the InfinityFree panel |
| Source code and documents | GitHub, public repository | Free | Yes |

There is no back end, database or API, so nothing else is hosted.

**Deployment steps**

1. Create the hosting account and the free subdomain `24b031639.freedev.app` (done by the owner on
   2026-12-06; the AI agent does not create accounts or enter passwords).
2. SSL: the panel answered that free subdomains "no longer support custom SSL certificates" and are
   covered by the host's system-wide certificate, so no certificate was requested. HTTPS worked at once.
3. File Manager → `htdocs` → deleted the two default files → "Zip & Extract" of
   `tsis01-site-upload.zip` (built from `src/`). Sizes in the File Manager matched the local files
   (`index.html` 14 034 B, `404.html` 3 322 B, `.htaccess` 588 B).
4. Ran the checks below in the browser and filled in this file.

The upload archive is built from `src/` only; documents, tools and evidence are never uploaded.

## Public URL

https://24b031639.freedev.app

## Release tag

`v1.0` is an annotated tag on `main`, created on 2026-12-06 after the checks below passed. A file
cannot contain the SHA of its own commit, so the 40-character SHA is written to
`submission/04_Demo.txt` in the next commit and into the MS Form.

v1.0 commit:

```
fed5147e04965fcd7befa28304660e2aeed46e0d
```

Check: `git rev-parse "v1.0^{commit}"`. (Plain `git rev-parse v1.0` prints the SHA of the tag object,
not of the commit.) The `src/` folder of the tagged commit is byte-for-byte the uploaded archive.
Commits after the tag only record the SHA; they do not change `src/`.

The tag was first created on commit `d212883` and moved the same day, before the form was submitted,
after the repository was renamed from `tsis01_24B031639` to the required `tsis01-24B031639`.

## Launch date

2026-12-06

## Screenshots

Local screenshots (before deployment): `docs/evidence/local-desktop-en.jpg`,
`docs/evidence/local-mobile-375-kk.jpg`, `docs/evidence/local-mobile-375-menu-open.jpg`.
Live screenshots: `docs/evidence/live-desktop-kk.jpg`, `docs/evidence/live-mobile-375-menu-plans.jpg`,
`docs/evidence/live-404.jpg`. Raw results: `docs/evidence/live-check-2026-12-06.md`.

## Checks on hosted site

| Check | How | Result |
| --- | --- | --- |
| HTTPS without warnings | open the URL | PASS (host's system-wide certificate) |
| `http://` → `https://`, no loop | open `http://…` in a browser | PASS: ends on `https://` (T-30). Status code not read: `curl` gets the bot check |
| Unknown page → translated 404 | open `/missing-page` | PASS: status 404, Kazakh 404 page (T-30) |
| Security headers applied | `fetch()` in the page | PASS: CSP, nosniff, Referrer-Policy, UTF-8 (T-31) |
| kk / ru / en, Kazakh letters correct | switch languages | PASS (T-29) |
| 375 px, no horizontal scroll, menu works | browser viewport 375×812 | PASS (T-35); real phones iPhone 16 and iPhone 15 Pro: PASS (T-34, T-36) |
| Lighthouse accessibility ≥ 90 | PageSpeed Insights, mobile | PASS: performance 99, accessibility 100, best practices 100, SEO 100 (T-33) |

## Hosting limitations

- InfinityFree restricts PHP `mail()` on free accounts, so the contact form uses `mailto:` (C-08).
- Free subdomain only; the site may show slow first loads or short downtime (RK-04).
- `mod_headers` is active: the security headers from `.htaccess` are sent (T-31).
- **Bot check:** on the first visit the host sends a small JavaScript page that sets a cookie and
  reloads with `?i=1`. Browsers pass it without the visitor noticing; `curl`, link checkers and other
  clients without JavaScript receive no site content. An automatic checker may therefore fail on the
  live URL; the same files are in `src/` of the repository.
- SSL is the host's shared certificate for its free domains; a custom certificate is not available.
