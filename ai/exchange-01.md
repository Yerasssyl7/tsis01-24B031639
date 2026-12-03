---
id: 1
date: 2026-12-03
tool: Claude Code (Claude desktop app, Code tab)
model: Claude Opus 5.5 (claude-opus-5-5)
stage: planning
---
## Prompt summary

Gave the agent the three course files (assignment slides, submission guide, repository template)
and asked it to split the TSIS #01 work into phases.

## Exact prompt

Attached files: `Lesson 14 - Software Engineering - TSIS 01.pdf`, `TSIS #01 Submission Guide.pdf`,
`tsis01-template.zip`, plus a screenshot of the MS Teams assignment page.

> так это проэкт по софтвейр инжинеринг и раздели работу по фазом

## Complete response

> Прочитал задание (Lesson 14), Submission Guide и шаблон `tsis01-template.zip`. Суть: личный
> сайт на 3 языках (kk/ru/en), сделанный через вайб-кодинг, с полной инженерной документацией,
> хостинг на InfinityFree, сдача через публичный GitHub-репо `tsis01-<StudentID>`.
>
> **Дедлайн: воскресенье, 6 декабря, 23:59** — осталось ~3,5 дня, поэтому фазы привязаны к дням.
>
> **Фаза 0 — Подготовка (сегодня, ~1 ч):** создать публичный репозиторий `tsis01-<StudentID>`
> из шаблона; зарегистрироваться на InfinityFree, получить бесплатный поддомен (ничего не
> покупать); выбрать вайб-платформу (Bolt.new и т.п., только free) и записать её в
> `submission.json`; с этого момента сохранять все ИИ-диалоги.
>
> **Фаза 1 — Требования и Agile-план, T1 (3 дек):** `docs/01_requirements.md` — аудитория, цели,
> scope, ограничения, риски, исключения; `docs/requirements.csv` — ≥8 FR, ≥6 NFR, ≥6 US с AC
> Given/When/Then, ≥2 итерации; приоритизированный бэклог; чекпоинт #01.
>
> **Фаза 2 — Контент, приватность, этика, T2 (3–4 дек):** инвентаризация контента на 3 языках с
> источником и владельцем каждого фото/иконки; классификация public/private/omitted; оценка
> рисков (оверshare, копирайт, ложные утверждения, bias, безопасность аккаунтов); безопасный
> способ связи.
>
> **Фаза 3 — Дизайн и UML, T3 (4 дек):** sitemap, low-fi вайрфреймы desktop+mobile, use-case
> или sequence и component или class диаграммы в `.mmd`/`.puml`; `docs/03_design.md` с
> архитектурой, навигацией, механизмом переключения языка и хранением; ≥2 дизайн-решения с
> trade-offs; чекпоинт #02.
>
> **Фаза 4 — Реализация + 3 языка, T4+T5 (4–5 дек):** первая версия через ИИ, точный первый
> промпт и первый рабочий output в `docs/evidence/`; семантический HTML/CSS/JS в `src/`;
> обязательные маркеры `data-testid="lang-kk|lang-ru|lang-en"`, `data-testid="menu"`,
> `<html lang>`, `data-section`, UTF-8, viewport, `<title>`, alt, без горизонтального скролла на
> 375px, без `http://`; ручная проверка переводов; README, AGENTS, LICENSES; регулярные
> коммиты; чекпоинт #03.
>
> **Фаза 5 — Тестирование + ИИ-ревью, T6+T7 (5 дек):** `docs/tests.csv` ≥12 тестов, каждый AC
> покрыт; автопроверки и ручное тестирование с другим человеком; ревью безопасности; агентное
> ревью с ≥3 accepted, ≥1 corrected, ≥1 rejected; `ai/exchange-01..06.md`; чекпоинт #04.
>
> **Фаза 6 — Деплой и запуск, T8 (5–6 дек):** загрузка `src/` в `htdocs`, HTTPS, проверка
> живого сайта, скриншоты, `06_deployment.md`, рефлексия 400–600 слов, `git tag v1.0`;
> чекпоинт #05.
>
> **Фаза 7 — Пакет сдачи (6 дек):** пять файлов в `submission/`, `submission.json`, MS Forms с
> 40-символьным SHA `v1.0`.
>
> Важно: только реальные тесты, ИИ-диалоги и чекпоинты; никаких паролей и личных данных в репо;
> оригинальный сайт.

TODO before submission: the block above is a condensed version. Replace it with the full response
text copied from the chat, because the guide requires the complete response.

## Output used

- The 7-phase plan is used as the project schedule and reflected in the backlog and iterations of
  `docs/01_requirements.md`.
- The list of mandatory automated-check markers became FR-02, FR-03, FR-04, FR-10 and NFR-01,
  NFR-04, NFR-08 in `docs/requirements.csv`.

## Problems found

- The plan assumed the first teacher checkpoint can happen on 3 December; the real checkpoint date
  depends on the teacher's schedule.
- The plan did not say what to do about the contact form on InfinityFree, which restricts PHP
  `mail()`.

## Changes made

- Added constraint C-08 and designed FR-13 / AC-11 so the contact form opens the visitor's mail
  client instead of sending mail from the server.
- Left the checkpoint dates empty until the checkpoints actually take place.

## Verification sources

- `Lesson 14 - Software Engineering - TSIS 01.pdf`, slides 17–35 and 49–51 (tasks, required
  content, checkpoints, definition of done).
- `TSIS #01 Submission Guide.pdf`, pages 1–3 (repository structure, file formats, automated-check
  markers).
