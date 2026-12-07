---
title: OpenAI Codex
slug: codex
category: tools
status: evaluating
tags: [coding-agent, cli, ide, cloud-agent, code-review, mcp, openai, rust]
homepage: https://openai.com/codex
license: Apache-2.0 (Codex CLI)
version_tested: 0.171.0
added: 2026-11-23
review_by: 2026-12-23
summary: Агент для разработки от OpenAI — open source CLI, IDE-расширение, desktop и облачные задачи — включён в планы ChatGPT, умеет ревью PR.
---

# OpenAI Codex

## Что это

«Codex CLI is a coding agent from OpenAI that runs locally on your computer».
Репозиторий `openai/codex` под Apache-2.0 (в дереве — `codex-rs/`).

Поверхности:

- CLI `codex` (интерактивный режим, `codex exec` — неинтерактивный,
  `codex review` — ревью без интерактива);
- IDE-расширение (VS Code, Cursor, Windsurf);
- desktop-приложение (`codex app`);
- облачный агент Codex Web (chatgpt.com/codex): задачи продолжаются при
  закрытом ноутбуке, `codex cloud` — забрать результат локально (experimental);
- автоматическое ревью pull request'ов на GitHub;
- плагины (`codex plugin`), MCP-серверы (`codex mcp`), песочница
  (`codex sandbox`), продолжение/форк сессий.

Доступ и цены (openai.com/codex): «Codex is included in your ChatGPT plan».
Plus — $20/мес, Pro — $100/мес, Business — $20/пользователь/мес (от 2 мест,
годовая оплата), Enterprise/Edu — по запросу. Вход через ChatGPT; API-ключ —
с дополнительной настройкой.

Установка: `curl -fsSL https://chatgpt.com/codex/install.sh | sh`,
`brew install --cask codex`, `npm install -g @openai/codex`, PowerShell-скрипт
для Windows, бинарники в GitHub Releases.

Не проверено по первоисточникам (документация developers.openai.com не
загрузилась): режимы песочницы и подтверждений, `AGENTS.md`, `config.toml`,
модели по умолчанию, обработка данных. Дополнить при пересмотре.

## Какую проблему решает

То же, что и Claude Code, — делегирование задач разработки агенту, плюс
облачное асинхронное выполнение задач и встроенное ревью PR; для команд с
ChatGPT-подписками — без отдельной оплаты агента.

## Как используем

Установлен и настроен локально (v0.171.0). Гипотеза: второй агент рядом с
Claude Code — независимое ревью изменений (`codex review`, ревью PR),
асинхронные облачные задачи; сравнение качества на одних и тех же задачах.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-codex.md) | Использовать OpenAI Codex | accepted |

## Результаты

См. [results.md](results.md).

## Ссылки

- Продукт и цены: https://openai.com/codex
- Репозиторий: https://github.com/openai/codex
- Документация: https://developers.openai.com/codex
- Codex Web: https://chatgpt.com/codex
- Security & Privacy: https://openai.com/security-and-privacy/

Внешний контекст: [Thoughtworks Technology Radar, Vol. 35](../../../docs/sources/thoughtworks-technology-radar-vol-35.md) — OpenAI Codex (Adopt, № 69). Рекомендации автора не меняют наш статус или результаты.
