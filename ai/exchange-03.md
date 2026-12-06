---
id: 3
date: 2026-12-05
tool: Claude Code (Claude desktop app, Code tab)
model: Claude Opus 5.5 (claude-opus-5-5)
stage: testing
---
## Prompt summary

I asked the agent to finish all remaining work. The first part of that work was testing the site
against the acceptance criteria in the built-in browser and recording real results.

## Exact prompt

````text
так полностью сделай все работу
````

("Do all the work completely.")

## Complete response

The response below is the agent's visible chat text, copied unchanged from the session log. The agent also used tools (shell, file edits, browser); their results are in the commits named under *Changes made*.

````text
Запускаю автоматические тесты сайта в браузере.
````
````text
Делаю скриншоты для доказательств: компьютер, телефон, страница 404.
````
````text
Нажимаю на пункт меню, проверяю переход, закрытие меню и запоминание языка после перезагрузки.
````
````text
Пока идёт ревью, записываю результаты тестов.
````

The agent then wrote `docs/tests.csv` and `docs/evidence/test-run-2026-12-05.md` from the console
output of its browser checks.

## Output used

`docs/tests.csv` (T-01…T-27), `docs/evidence/test-run-2026-12-05.md`, `tools/check_site.py`,
screenshots `docs/evidence/local-*.jpg`.

## Problems found

- T-03: page jumped 48 px when switching language (AC-02 failed).
- T-15: `aria-labelledby="intro-title"` pointed to a missing id.
- T-19: my personal Gmail address is in the commit author metadata of this public repository.
- T-20: KinoTap repository contains a SQLite database with a user and a Django development key.
- AI limitation: the agent cannot open a real mail client or test on a real phone, so AC-11 was only
  checked at URL level (T-27) and manual tests are still pending.

## Changes made

Scroll anchoring in `setLanguage()` and the missing id (commit `e9e406f`); D-07 and D-08 are
documented and wait for my decision.

## Verification sources

Retests T-04 and T-16 after the fixes; `python -I tools/check_site.py src` → 46/46.
