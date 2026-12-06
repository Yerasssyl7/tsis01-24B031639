# Deployment and launch

> Status on 2026-12-05: the site is **not deployed yet**. This file describes the prepared deployment
> and lists what will be checked. Sections marked _pending_ are filled in only after it really happens.

## Hosting platforms (all must use HTTPS)

| Part | Platform | Plan | HTTPS |
| --- | --- | --- | --- |
| Website (static files) | InfinityFree, Apache `htdocs` | Free, free subdomain (nothing bought) | Free SSL certificate issued in the InfinityFree panel |
| Source code and documents | GitHub, public repository | Free | Yes |

There is no back end, database or API, so nothing else is hosted.

**Deployment steps**

1. Create the hosting account and a free subdomain (suggested `24b031639.freedev.app`). Done by the
   owner; the AI agent does not create accounts or enter passwords.
2. Issue the free SSL certificate and wait until `https://` opens without a warning. This must be done
   **before** uploading `.htaccess`, because `.htaccess` forces HTTPS.
3. File Manager → `htdocs` → delete the default page → upload the contents of `src/` (`index.html`,
   `404.html`, `.htaccess`, `favicon.svg`, `css/`, `js/`) directly into `htdocs`.
4. Run the checks below and fill in this file.

The upload archive is built from `src/` only; documents, tools and evidence are never uploaded.

## Public URL

_Pending._

## Release tag

`v1.0` will be created on the commit that is deployed, after the checks below pass. The 40-character
SHA (`git rev-parse v1.0`) goes into the MS Form.

## Launch date

_Pending._

## Screenshots

Local screenshots (before deployment): `docs/evidence/local-desktop-en.jpg`,
`docs/evidence/local-mobile-375-kk.jpg`, `docs/evidence/local-mobile-375-menu-open.jpg`.
Live screenshots: _pending_.

## Checks on hosted site

| Check | How | Result |
| --- | --- | --- |
| HTTPS without warnings | open the URL | _pending_ |
| `http://` → `https://` (301, no loop) | `curl -I http://…` | _pending_ (T-30) |
| Unknown page → translated 404 | open `/no-such-page` | _pending_ (T-30) |
| Security headers applied | `curl -I https://…` | _pending_ (T-31) |
| kk / ru / en, Kazakh letters correct | switch languages | _pending_ (T-29) |
| 375 px, no horizontal scroll, menu works | real phone | _pending_ (T-29) |
| Lighthouse accessibility ≥ 90 | Chrome DevTools | _pending_ (T-33) |

## Hosting limitations

- InfinityFree restricts PHP `mail()` on free accounts, so the contact form uses `mailto:` (C-08).
- Free subdomain only; the site may show slow first loads or short downtime (RK-04).
- Whether `mod_headers` is active on the free plan is unknown; the headers are wrapped in
  `<IfModule>` so the site works either way.
- The free plan injects nothing into static HTML as far as known; to be confirmed on the live site.
