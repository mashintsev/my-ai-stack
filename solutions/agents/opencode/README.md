---
title: OpenCode
slug: opencode
category: agents
status: candidate
tags: [coding-agent, cli, agent-harness, mcp, open-source]
homepage: https://opencode.ai/
license: MIT
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Открытый coding-agent с CLI и desktop-приложением, субагентами, разрешениями и выбором model provider.
---

# OpenCode

## Что это

Open-source coding-agent под MIT с терминальным интерфейсом и desktop-приложением.
Встроенные режимы `build` и `plan` разделяют полный доступ и read-only исследование;
есть субагент для поиска и многошаговых задач. Поддерживает внешние model providers
и расширяется через конфигурацию и MCP.

## Какую проблему решает

Позволяет использовать агентный цикл разработки без жёсткой привязки harness к одному
поставщику модели. Явные режимы доступа уменьшают риск изменений во время исследования
и планирования.

## Место в текущем стеке

Дополняет и заменяет в отдельных сценариях [Claude Code](../claude-code/),
[Codex CLI](../codex-cli/) и [Aider](../aider/). [MCP](../../frameworks/model-context-protocol/)
остаётся общим слоем инструментов; для программного harness внутри приложения ближе
[Claude Agent SDK](../../frameworks/claude-agent-sdk/) или agent framework.

## Как используем

Пока не используем. Гипотеза — применять как открытый клиент для сравнения моделей на
одинаковых coding-задачах и как read-only навигатор в режиме `plan`. Сначала проверить
передачу кода выбранному provider, политику разрешений и стабильность desktop beta.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **OpenCode** | Local CLI/desktop; MIT | Открытость, выбор моделей, built-in agents | Desktop beta; результат и стоимость зависят от provider |
| Codex CLI | Local clients + cloud models; Apache-2.0 CLI | Нативная интеграция с OpenAI и открытый harness | Привязка к сервису и моделям OpenAI |
| Claude Code | Local clients + cloud service; proprietary | Зрелые hooks, skills, MCP и permissions | Proprietary и зависимость от подписки/API |
| goose | Local CLI/desktop, embeddable runtime; Apache-2.0 | MCP/ACP, local models, переиспользуемый runtime | oi-kit alpha; шире область, чем только coding CLI |
| Aider | Local CLI; Apache-2.0 | Простой Git-цикл и local-LLM сценарии | Меньше встроенных механизмов orchestration/governance |

## Публичные референсы

- [Официальная документация](https://opencode.ai/docs/).
- [Модель встроенных агентов](https://opencode.ai/docs/agents/).
- [Репозиторий, установка и исходный код](https://github.com/anomalyco/opencode).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; сценарии установки и запуска приведены в официальном quickstart.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-opencode.md) | Пробовать OpenCode | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Сайт OpenCode](https://opencode.ai/).
- [Лицензия MIT](https://github.com/anomalyco/opencode/blob/dev/LICENSE).

Внешний контекст: [Thoughtworks Technology Radar, Vol. 35](../../../docs/sources/thoughtworks-technology-radar-vol-35.md) — OpenCode (Adopt, № 70). Рекомендации автора не меняют наш статус или результаты.
