---
title: Claude Code
slug: claude-code
category: agents
status: evaluating
tags: [coding-agent, cli, agent-harness, mcp, hooks, aipdlc]
homepage: https://code.claude.com/
license: Proprietary
version_tested:
added: 2026-11-25
review_by: 2027-01-14
summary: Агентный coding-инструмент с инженерным циклом, инструментами, hooks, MCP и несколькими поверхностями запуска.
---

# Claude Code

## Что это

Агентный инструмент разработки, который читает код, редактирует файлы, запускает
команды и интегрируется с внешними системами. Работает в терминале, IDE, desktop,
browser и CI; поддерживает MCP, CLAUDE.md, skills, hooks и параллельных агентов.

## Какую проблему решает

Переносит многошаговые coding-задачи в управляемый цикл «рассуждение → действие →
наблюдение», сохраняя возможности проверки, ограничения разрешений и автоматизации.

## Рекомендация whitepaper

Раздел 4.1, с. 72, включает Claude Code в стек IDP. В разделе 4.2, с. 75, документ
прямо рекомендует строить среду агентов вокруг шаблона его инженерного цикла и
интегрировать её через MCP/A2A. Рекомендуется прежде всего архитектурный подход,
а не обязательная покупка конкретной подписки.

## Как используем

Используется как среда текущей работы, но измерений по методике PDLC нет.
Потенциальный сценарий — воспроизвести требования к разрешениям, журналированию,
контексту и восстановлению, затем оценивать их отдельно от выбора модели.

## Дополнения текущего стека

[Codex CLI](../codex-cli/), [OpenCode](../opencode/) и [goose](../goose/) расширяют
набор harness для сравнения. [Claude Agent SDK](../../frameworks/claude-agent-sdk/)
переносит инженерный цикл Claude Code в программируемые приложения. [Spec Kit](../../asdlc/spec-kit/),
[OpenSpec](../../asdlc/openspec/) и [BMad Method](../../asdlc/bmad-method/) добавляют
процесс спецификаций, а [Inspect AI](../../asdlc/inspect-ai/) — внешние agent evals.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение |
|---|---|---|---|
| **Claude Code** | Local CLI/IDE + cloud services; proprietary | Зрелый harness, hooks, MCP, несколько поверхностей | Стоимость, внешние зависимости, доступность |
| Codex CLI | Local CLI + cloud models; proprietary service | Терминальный coding-agent и автоматизация | Зависимость от провайдера и модели |
| Aider | Local CLI; Apache-2.0, модели на выбор | Открытый Git-ориентированный workflow, локальные модели | Меньше встроенных корпоративных механизмов |
| OpenHands | Self-hosted; MIT | Открытая агентная платформа и sandbox-варианты | Сложнее развёртывание и эксплуатация |

## Публичные референсы

- [Официальный обзор и сценарии](https://docs.anthropic.com/en/docs/claude-code/overview).
- [Quickstart](https://docs.anthropic.com/en/docs/claude-code/quickstart).
- [Настройки разрешений](https://docs.anthropic.com/en/docs/claude-code/settings#permissions).

## Адаптация

Пока отдельной адаптации в каталоге нет; см. [`adapted/`](adapted/).

## Примеры

Публичные примеры команд и CI приведены в официальном обзоре; собственных
воспроизводимых примеров в каталоге нет.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-claude-code.md) | Пробовать Claude Code | superseded |
| [0002](adr/0002-pilot.md) | Начать пилот Claude Code как среды агента | accepted |

## Результаты

См. [results.md](results.md). Собственных измерений по PDLC нет.

## Ссылки

- [AI-Disrupt PDLC whitepaper, разделы 4.1–4.2, с. 72 и 75](https://aipdlc.ru/documents/ru/whitepaper_full_ru.pdf).
- [Документация Claude Code](https://docs.anthropic.com/en/docs/claude-code/overview).
