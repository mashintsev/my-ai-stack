---
title: Claude Code
slug: claude-code
category: tools
status: evaluating
tags: [coding-agent, cli, ide, mcp, hooks, skills, subagents, anthropic]
homepage: https://claude.com/product/claude-code
license: проприетарная (Anthropic Commercial Terms of Service)
version_tested: 2.1.330
added: 2026-11-23
review_by: 2026-12-23
summary: Агентный ассистент Anthropic для разработки — терминал, IDE, desktop, веб, Slack и CI — с CLAUDE.md, хуками, скиллами, сабагентами, плагинами и MCP.
---

# Claude Code

## Что это

«An agentic coding tool that reads your codebase, edits files, runs commands,
and integrates with your development tools». Разработчик — Anthropic.
Лицензия проприетарная: «© Anthropic PBC. All rights reserved. Use is subject
to Anthropic's Commercial Terms of Service».

Поверхности: CLI `claude`; VS Code (и Cursor), JetBrains; desktop (macOS,
Windows, Linux beta); веб claude.ai/code и мобильные приложения; Slack;
GitHub Actions и GitLab CI/CD.

Расширяемость:

- `CLAUDE.md` (читает и `AGENTS.md`), авто-память;
- хуки — shell-команды до/после действий агента;
- скиллы, slash-команды, плагины;
- сабагенты для параллельной работы;
- MCP-серверы;
- headless-режим `claude -p` для скриптов и CI; Agent SDK для собственных агентов;
- режимы разрешений, allow/deny-правила, песочница (на Windows — только WSL 2).

Доступ: подписки Pro / Max / Ultra / Team / Enterprise или Console (API по
стандартным ценам); провайдеры Amazon Bedrock, Google Cloud Agent Platform,
Microsoft Foundry. Бесплатный план claude.ai Claude Code не включает. Team —
$20 за место в месяц при годовой оплате (2–150 мест).

Данные и приватность (по data-usage):

- коммерческие условия (Team, Enterprise, API, сторонние платформы):
  код и промпты не используются для обучения без opt-in, хранение 30 дней;
- consumer-планы (Pro/Max/Ultra): обучение — по выбору пользователя
  (хранение 5 лет при согласии, 30 дней без);
- локальные транскрипты в открытом виде в `~/.claude/projects/` (30 дней,
  `cleanupPeriodDays`);
- `/feedback`, `/bug`, `/share` отправляют разговор Anthropic (хранение 5 лет);
- отключение телеметрии: `DISABLE_TELEMETRY`, `DISABLE_ERROR_REPORTING`,
  `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC`.

Установка: `curl -fsSL https://claude.ai/install.sh | bash`, Homebrew
(`brew install --cask claude-code`), WinGet, apt/dnf/apk; npm помечен
в README как deprecated. Нативная установка обновляется автоматически.

## Какую проблему решает

Делегирование агенту многошаговых задач разработки (чтение кода, правки,
запуск тестов, git) с расширяемой обвязкой под процесс команды: правила
(`CLAUDE.md`), автоматизация (хуки), повторяемые процедуры (скиллы),
интеграции (MCP), запуск в CI.

## Как используем

Основной агент в этом каталоге и в повседневной разработке (v2.1.330):
скиллы репозитория (`add-solution`, `write-adr`, `record-results`,
`catalog-sync`), глобальный хук RTK, MCP. Сценарии и границы в команде —
предмет ADR.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-claude-code.md) | Использовать Claude Code | accepted |

## Результаты

См. [results.md](results.md).

## Ссылки

- Продукт: https://claude.com/product/claude-code
- Документация: https://code.claude.com/docs/en/overview
- Установка: https://code.claude.com/docs/en/setup
- Использование данных: https://code.claude.com/docs/en/data-usage
- Репозиторий (issues, changelog): https://github.com/anthropics/claude-code
- Changelog: https://github.com/anthropics/claude-code/blob/main/CHANGELOG.md

- [Claude Code Ultimate Guide: разбор источника](../../../docs/sources/claude-code-ultimate-guide.md) — сторонний справочник, сопутствующие инструменты и рекомендации по актуальности инструкций; не официальная спецификация Claude Code.

- [Разбор Context Engineering Anthropic](../../../docs/sources/anthropic-context-engineering.md) — описание гибридной загрузки материалов и сокращения истории на дату публикации (29.09.2025), не спецификация текущего релиза.
