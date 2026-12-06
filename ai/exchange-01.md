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

Copied unchanged from the session log (the agent's visible chat text; it also read the attached files with tools).

````text
Я прочитал задание (Lesson 14), Submission Guide и шаблон `tsis01-template.zip`. Задание — это личный сайт на трёх языках (kk/ru/en), сделанный с помощью ИИ («вайб-кодинг»), с документами по каждому этапу разработки. Сайт размещается на InfinityFree, сдаётся публичный GitHub-репозиторий `tsis01-<StudentID>`.

**Дедлайн: воскресенье, 6 декабря, 23:59.** Сегодня 3 декабря, осталось около 3,5 дней, поэтому фазы распределены по дням.

---

## Фаза 0 — Подготовка (сегодня, ~1 ч)
- Создать **публичный** репозиторий `tsis01-<StudentID>` из шаблона.
- Зарегистрироваться на InfinityFree и получить бесплатный поддомен (ничего не покупать).
- Выбрать платформу для вайб-кодинга (Bolt.new и т.п., только бесплатно) и указать её в `submission.json`.
- С этого момента **сохранять все ИИ-диалоги**: они нужны для `ai/exchange-01..06.md`. Этот разговор тоже подходит: инструмент Claude Code, модель Opus 5.5, этап planning.

## Фаза 1 — Требования и Agile-план: T1 (3 дек)
- `docs/01_requirements.md`: аудитория, цели, границы проекта, ограничения, риски, что не входит в проект.
- `docs/requirements.csv`: **≥8 FR, ≥6 NFR, ≥6 US**, к каждой истории (US) критерии приёмки в формате Given/When/Then, **≥2 итерации**. NFR должны покрывать адаптивность, удобство, доступность, приватность, безопасность, производительность и поддерживаемость.
- Приоритизированный бэклог.
- 🔹 Чекпоинт #01 с преподавателем → `docs/08_checkpoints.md`

## Фаза 2 — Контент, приватность, этика: T2 (3–4 дек)
- `docs/02_content_privacy.md`: список контента на трёх языках, источник и владелец каждого фото или иконки.
- Пометить каждое личное данное как public, private или omitted. **Не публиковать** телефон, адрес, оценки и документы.
- Оценка рисков: лишняя откровенность, авторские права, ложные утверждения, предвзятость сгенерированного текста, безопасность аккаунтов.
- Безопасный способ связи (например, отдельная почта или LinkedIn).
- Нужен сам контент: KBTU, специальность, школа, предметы, хобби, достижения, проекты, планы.

## Фаза 3 — Дизайн и UML: T3 (4 дек)
- `docs/diagrams/`: карта сайта, low-fi вайрфреймы для desktop и mobile, **use-case или sequence** и **component или class** в формате `.mmd` или `.puml`.
- `docs/03_design.md`: архитектура, структура страниц, навигация, переключение языка (например, JSON-словари с хранением выбора в `localStorage`), где хранится контент.
- **≥2 дизайн-решения с компромиссами** (например, одна страница или несколько; JS i18n или отдельные HTML на каждый язык).
- 🔹 Чекпоинт #02

## Фаза 4 — Реализация и три языка: T4 + T5 (4–5 дек)
- Сгенерировать первую версию по требованиям. **Точный первый промпт и первый рабочий результат** сохранить в `docs/evidence/`.
- Код в `src/`: семантический HTML, CSS, JS.
- Обязательные маркеры для автопроверки:
  - кнопки `data-testid="lang-kk|lang-ru|lang-en"`, для мобильного меню `data-testid="menu"`;
  - `<html lang>` меняется при переключении языка;
  - разделы `data-section`: intro, education, subjects, activities, projects, plans, contact, privacy;
  - `meta charset="utf-8"`, viewport, осмысленный `<title>`, `alt` у всех картинок;
  - на ширине 375px нет горизонтального скролла, нет ассетов по `http://`.
- Перевести вручную и проверить все тексты, кнопки и мета-данные. Отдельно проверить казахские буквы (ә, ғ, қ, ң, ө, ұ, ү, һ, і).
- `README.md`, `AGENTS.md`, `LICENSES.md`. Коммитить **регулярно**, не одним коммитом.
- 🔹 Чекпоинт #03

## Фаза 5 — Тестирование и ИИ-ревью: T6 + T7 (5 дек)
- `docs/tests.csv`: **≥12 тестов**, каждый критерий приёмки (AC) покрыт хотя бы одним. Темы: навигация, языки, адаптивность, ссылки, формы, доступность, браузеры, ошибки, проверка задеплоенного сайта.
- Автоматические проверки (Lighthouse, W3C validator) и **ручное тестирование с другим человеком**.
- `docs/04_testing.md`: HTTPS, валидация ввода, работа с секретами, корректная обработка ошибок, бэкап.
- Попросить ИИ сделать ревью кода. В `docs/05_ai_review.md` таблица: **≥3 accepted, ≥1 corrected, ≥1 rejected**.
- `ai/exchange-01..06.md`, по одному на этап: planning, implementation, testing, debugging, refactoring, review.
- 🔹 Чекпоинт #04

## Фаза 6 — Деплой и запуск: T8 (5–6 дек)
- Загрузить `src/` в `htdocs` через File Manager или FTP и включить HTTPS.
- Проверить живой сайт на всех трёх языках, на desktop и mobile, сделать скриншоты.
- `docs/06_deployment.md`, `docs/07_reflection.md` (400–600 слов).
- `git tag v1.0` и `git push origin v1.0`.
- 🔹 Чекпоинт #05

## Фаза 7 — Пакет сдачи (6 дек, до 23:59)
- `submission/`: `01_Report.pdf` и `03_AI_Evidence.pdf` (собираются из .md и .csv), `02_Source.txt`, `04_Demo.txt`, `05_presentation.pptx`.
- Заполнить `submission.json`.
- Отправить MS Forms: полный 40-символьный SHA от `v1.0` (`git rev-parse v1.0`) и приложить `submission.json`.

---

**Важно по правилам:**
- Тесты, ИИ-диалоги и чекпоинты должны быть **настоящими**. Если чекпоинта с преподавателем не было, так и пишите.
- В репозитории не должно быть паролей и личных данных, в том числе в истории коммитов.
- Сайт должен быть уникальным: за похожие сайты проваливают обоих авторов.

Чтобы начать фазу 1, мне нужны ваш Student ID и основная информация о вас: специальность в KBTU, школа, интересы, достижения, проекты и планы. Указывайте только то, что готовы опубликовать.
````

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
