# Live site check, 2026-12-06

URL: https://24b031639.freedev.app — checked by Claude Code in the built-in Chromium browser of the
Claude desktop app (Windows 11). The script ran in the page console; results are copied as returned.

## Upload check

File Manager sizes matched `src/`: `.htaccess` 588 B, `404.html` 3.24 KB (3 322 B), `favicon.svg` 219 B,
`index.html` 13.71 KB (14 034 B), plus `css/` and `js/`.

`curl -I https://24b031639.freedev.app/` → `schannel: server closed abruptly`; `curl -I http://…` →
`Empty reply from server`. DNS resolved to 185.27.134.102. The host shows a JavaScript bot check to
clients without JavaScript, so all checks below were done in a browser.

## T-29 languages, T-31 headers, T-30 404 (one script, desktop viewport 1024 px)

```
first load (browser language ru): https://24b031639.freedev.app/?i=1  (?i=1 added by the host's bot check)
kk: lang=kk  title="Аманбек Ерасыл — ақпараттық жүйелер студенті"  aria-pressed=true
en: lang=en  title="Amanbek Yerassyl — Information Systems student"  aria-pressed=true
ru: lang=ru  title="Аманбек Ерасыл — студент информационных систем"  aria-pressed=true
Kazakh letters found on the page: ә ғ қ ң ө ұ ү і   (һ does not occur in the text)
data-section elements: 8
resources: /css/styles.css 200, /js/i18n.js 200, /js/app.js 200
headers of /:
  content-type: text/html; charset=UTF-8
  content-security-policy: default-src 'self'; img-src 'self' data:; form-action 'self'; frame-ancestors 'none'; base-uri 'self'
  x-content-type-options: nosniff
  referrer-policy: strict-origin-when-cross-origin
  strict-transport-security: (none — deliberately not set)
  server: openresty
/missing-page-test: status 404, body is the custom 404 page
```

## T-30 redirect and 404 page

- Navigated to `http://24b031639.freedev.app/` → the browser ended on `https://24b031639.freedev.app/`.
- `https://24b031639.freedev.app/missing-page` → status 404, Kazakh text "Бет табылмады", styles
  loaded, link back home. Screenshot: `live-404.jpg`.

## T-35 375 px (viewport emulation)

```
before: innerWidth 375, scrollWidth 375, menu button visible
after opening the menu: aria-expanded=true
after tapping "Жоспарлар": aria-expanded=false, location.hash=#plans, #plans top = 64 px
```
Screenshot: `live-mobile-375-menu-plans.jpg`. Desktop screenshot: `live-desktop-kk.jpg`.

Not covered here: a real phone and a real mail client (T-34), Firefox/Safari (T-32), Lighthouse (T-33).
