// Drives headless Microsoft Edge over the DevTools protocol and runs the site checks.
// Usage (site served on :8765): node tools/edge_test.mjs "C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe" docs/evidence
// Works with Chrome too. Prints a JSON report; exit code 1 if any check fails.
import { spawn } from "node:child_process";
import { mkdtempSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";

const [edge, shotDir] = process.argv.slice(2);
const BASE = "http://localhost:8765";
const profile = mkdtempSync(join(tmpdir(), "edge-test-"));
const proc = spawn(edge, ["--headless=new", "--remote-debugging-port=9333", `--user-data-dir=${profile}`, "--no-first-run", "about:blank"], { stdio: "ignore" });
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

let targets;
for (let i = 0; i < 50; i++) {
  try { targets = await (await fetch("http://127.0.0.1:9333/json")).json(); if (targets.find((t) => t.type === "page")) break; } catch {}
  await sleep(200);
}
const version = await (await fetch("http://127.0.0.1:9333/json/version")).json();
const ws = new WebSocket(targets.find((t) => t.type === "page").webSocketDebuggerUrl);
await new Promise((r) => ws.addEventListener("open", r));
let id = 0; const pending = new Map(); const consoleErrors = [];
ws.addEventListener("message", (m) => {
  const msg = JSON.parse(m.data);
  if (msg.id && pending.has(msg.id)) { pending.get(msg.id)(msg); pending.delete(msg.id); }
  if (msg.method === "Runtime.exceptionThrown") consoleErrors.push(msg.params.exceptionDetails.text);
  if (msg.method === "Runtime.consoleAPICalled" && ["error", "warning"].includes(msg.params.type)) consoleErrors.push(msg.params.args.map((a) => a.value).join(" "));
});
const cmd = (method, params = {}) => new Promise((r) => { const i = ++id; pending.set(i, r); ws.send(JSON.stringify({ id: i, method, params })); });
const run = async (expr) => {
  const r = await cmd("Runtime.evaluate", { expression: `(async () => { ${expr} })()`, awaitPromise: true, returnByValue: true });
  if (r.result.exceptionDetails) throw new Error(JSON.stringify(r.result.exceptionDetails));
  return r.result.result.value;
};
const go = async (url) => { await cmd("Page.navigate", { url }); await sleep(900); };
const shot = async (name) => { const r = await cmd("Page.captureScreenshot", { format: "jpeg", quality: 80 }); writeFileSync(join(shotDir, name), Buffer.from(r.result.data, "base64")); };

await cmd("Page.enable"); await cmd("Runtime.enable");
const results = [];
const check = (name, ok, detail) => results.push({ name, ok: !!ok, detail });

// Desktop
await cmd("Emulation.setDeviceMetricsOverride", { width: 1280, height: 800, deviceScaleFactor: 1, mobile: false });
await go(BASE + "/");
let r = await run(`localStorage.clear(); return {lang: document.documentElement.lang, stored: localStorage.getItem("lang")}`);
for (const code of ["ru", "en", "kk"]) {
  const v = await run(`document.querySelector('[data-testid="lang-${code}"]').click();
    const bad = [...document.querySelectorAll("[data-i18n]")].filter(e => e.textContent !== I18N["${code}"][e.getAttribute("data-i18n")]).length;
    return {lang: document.documentElement.lang, title: document.title, total: document.querySelectorAll("[data-i18n]").length, bad};`);
  check(`switch to ${code}`, v.lang === code && v.bad === 0, v);
}
r = await run(`document.querySelector('[data-testid="lang-en"]').click();
  document.getElementById("projects").scrollIntoView(); await new Promise(r => setTimeout(r, 100));
  const before = document.getElementById("projects").getBoundingClientRect().top;
  document.querySelector('[data-testid="lang-ru"]').click();
  return Math.round(document.getElementById("projects").getBoundingClientRect().top - before);`);
check("scroll drift on switch EN->RU at #projects", r === 0, `${r} px`);
await shot("edge-desktop-ru.jpg");
r = await run(`const f = document.getElementById("contact-form");
  f.dispatchEvent(new Event("submit", {cancelable: true}));
  const ru = [...document.querySelectorAll(".form-error:not([hidden])")].map(e => e.textContent);
  const focus = document.activeElement.id;
  document.querySelector('[data-testid="lang-en"]').click();
  const en = [...document.querySelectorAll(".form-error:not([hidden])")].map(e => e.textContent);
  return {ru, en, focus};`);
check("form errors shown and re-translated", r.ru.length === 2 && r.en.every((t) => /^Please/.test(t)) && r.focus === "cf-name", r);
r = await run(`let captured = null;
  navigation.addEventListener("navigate", e => { captured = e.destination.url; if (e.cancelable) e.preventDefault(); }, {once: true});
  document.getElementById("cf-name").value = "Edge Test";
  document.getElementById("cf-message").value = "Message from Edge & co=1";
  document.getElementById("contact-form").dispatchEvent(new Event("submit", {cancelable: true}));
  await new Promise(r => setTimeout(r, 200));
  return captured;`);
check("mailto URL built and encoded", r && r.startsWith("mailto:ye_amanbek@kbtu.kz?subject=") && r.includes("%26%20co%3D1"), r);
await go(BASE + "/");
r = await run(`return {lang: document.documentElement.lang, title: document.title}`);
check("language remembered after reload", r.lang === "en", r);

// Mobile 375
await cmd("Emulation.setDeviceMetricsOverride", { width: 375, height: 812, deviceScaleFactor: 2, mobile: true });
await go(BASE + "/");
r = await run(`document.querySelector('[data-testid="lang-kk"]').click();
  const sw = document.documentElement.scrollWidth, iw = innerWidth;
  const menu = document.querySelector('[data-testid="menu"]'); const mr = menu.getBoundingClientRect();
  return {sw, iw, menuVisible: getComputedStyle(menu).display !== "none", menuSize: [Math.round(mr.width), Math.round(mr.height)]};`);
check("375 px: no horizontal scroll, menu button visible", r.sw <= r.iw && r.menuVisible && r.menuSize[0] >= 44, r);
await shot("edge-mobile-375-kk.jpg");
r = await run(`const menu = document.querySelector('[data-testid="menu"]'); menu.click();
  const opened = document.getElementById("site-nav").classList.contains("open");
  document.querySelector('#site-nav a[href="#projects"]').click(); await new Promise(r => setTimeout(r, 400));
  return {opened, closed: !document.getElementById("site-nav").classList.contains("open"), expanded: menu.getAttribute("aria-expanded"), hash: location.hash,
          top: Math.round(document.getElementById("projects").getBoundingClientRect().top)};`);
check("375 px: menu opens, link scrolls and closes it", r.opened && r.closed && r.hash === "#projects" && r.top >= 0 && r.top < 120, r);

// 404 page
await cmd("Emulation.setDeviceMetricsOverride", { width: 1280, height: 800, deviceScaleFactor: 1, mobile: false });
await go(BASE + "/404.html");
r = await run(`document.querySelector('[data-testid="lang-en"]').click(); return {title: document.title, lang: document.documentElement.lang,
  css: getComputedStyle(document.body).fontFamily.includes("Segoe") || getComputedStyle(document.body).fontFamily.length > 10}`);
check("404 page translated and styled", /Page not found/.test(r.title) && r.lang === "en" && r.css, r);
check("no console errors or warnings", consoleErrors.length === 0, consoleErrors);

console.log(JSON.stringify({ browser: version.Browser, results }, null, 1));
ws.close(); proc.kill();
process.exit(results.every((x) => x.ok) ? 0 : 1);
