---
id: 2
date: 2026-12-03
tool: Claude Code (Claude desktop app, Code tab)
model: Claude Opus 5.5 (claude-opus-5-5)
stage: implementation
---
## Prompt summary

After the requirements, content and design documents were done, I asked the agent to prepare the
single prompt for Bolt.new from those documents.

## Exact prompt

````text
давай с bolt.new
````

(Context: the agent had already written `docs/01–03` with me in the same session, so "давай с bolt.new"
— "let's go with bolt.new" — meant "write the Bolt.new prompt from these documents".)

## Complete response

The response below is the agent's visible chat text, copied unchanged from the session log. The agent also used tools (shell, file edits, browser); their results are in the commits named under *Changes made*.

````text
Промпт для Bolt.new готов: [docs/evidence/initial-prompt.md](docs/evidence/initial-prompt.md). Он уже отправлен на GitHub, в ветку `feat/t4-implementation`.

В промпт вошли все ваши факты, 8 разделов, обязательные маркеры для автопроверки, требования к трём языкам, мобильное меню, контактная форма через `mailto:`, страница 404 и `.htaccess`. Отдельно я запретил Bolt использовать React и npm: по умолчанию он делает проект на React, а InfinityFree нужны простые HTML, CSS и JS.

**Что делать:**
1. Откройте файл и скопируйте **всё, что между двумя линиями `---`**: от «Build a personal website…» до «…any requirement you could not meet.»
2. На **bolt.new** войдите через бесплатный аккаунт, вставьте промпт и отправьте его **одним сообщением**. Бесплатных токенов мало, поэтому не просите ничего дополнительно.
3. Когда Bolt закончит, сохраните:
   - **ответ Bolt в чате целиком**: скопируйте весь текст и пришлите мне;
   - **скриншот** превью;
   - **файлы**: кнопка скачивания (Download / Export → zip). Скажите, куда сохранили zip, я сам разложу его по `src/` и `docs/evidence/first-output/`;
   - **ссылку на проект в Bolt** из адресной строки. Она нужна для `submission.json`.
4. Запишите **дату отправки**.

Чинить ничего не нужно, даже если что-то получится криво. Задание требует сохранить именно **первый результат как есть**. Дорабатывать будем после, и каждое исправление станет доказательством для отчёта.

Если хотите сохранить эту работу, я могу перенести сессию в папку, которую вы выберете.
````

## Output used

`docs/evidence/initial-prompt.md` — the exact text later pasted into Bolt.new.

## Problems found

- I first did not understand which part to paste (I pasted the whole rendered Markdown page back to
  the agent). The agent explained that only the text between the two `---` lines is the prompt.
- Bolt.new by default generates React + Vite; InfinityFree needs plain files. The prompt forbids
  frameworks and npm explicitly.

## Changes made

Prompt saved as evidence before sending; nothing in it was changed after Bolt ran.

## Verification sources

Bolt's output really was plain HTML/CSS/JS (`docs/evidence/first-output/`), which shows the
"no frameworks" instruction worked. Facts in the prompt were checked against my own answers in
`docs/02_content_privacy.md`.
