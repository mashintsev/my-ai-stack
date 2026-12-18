---
title: Codex CLI
slug: codex-cli
category: agents
status: evaluating
tags: [coding-agent, cli, agent-harness, sandbox, open-source]
homepage: https://developers.openai.com/codex/cli
license: Apache-2.0 (CLI); proprietary service
version_tested:
added: 2026-11-25
review_by: 2027-01-14
summary: Открытый локальный coding-agent OpenAI с CLI, IDE и desktop-поверхностями, sandbox и облачными моделями.
---

# Codex CLI

## Что это

Coding-agent OpenAI, который запускается локально, читает и изменяет проект,
выполняет команды и работает через терминал. Тот же продукт имеет IDE и desktop
поверхности; облачный Codex Web является отдельным сценарием. Исходный код CLI
доступен под Apache-2.0, а использование моделей и аккаунта регулируется условиями
сервиса OpenAI.

## Какую проблему решает

Даёт исполняющий контур для многошаговых задач разработки: модель получает инструменты,
контекст проекта и наблюдаемые результаты команд вместо одноразовой генерации кода.
Локальный запуск позволяет встроить агента в привычный Git и terminal workflow.

## Место в текущем стеке

Прямая альтернатива [Claude Code](../claude-code/), [OpenCode](../opencode/) и
[Aider](../aider/). MCP может подключать внешние инструменты, а OpenTelemetry и
существующие хранилища остаются независимой инфраструктурой, а не частью CLI.

## Как используем

Локальный агент читает инструкции, вызывает MCP и проверяет изменения каталога. Гипотеза пилота — сравнить Codex CLI и текущий harness на одном
наборе задач с одинаковыми критериями приёмки, фиксируя разрешения, вмешательства,
стоимость и результат. Облачную передачу кода и требования аккаунта проверить до передачи данных.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **Codex CLI** | Local CLI/IDE/desktop + cloud models; Apache-2.0 CLI | Открытый harness, несколько поверхностей, OpenAI-интеграция | Зависимость от сервиса и доступных моделей; условия аккаунта отдельно |
| Claude Code | Local clients + cloud service; proprietary | Hooks, skills, MCP и развитые разрешения | Proprietary harness и внешняя зависимость |
| OpenCode | Local CLI/desktop; MIT | Открытый клиент и выбор провайдеров | Качество зависит от модели и конфигурации; desktop beta |
| Aider | Local CLI; Apache-2.0 | Git-ориентированный workflow и локальные модели | Меньше встроенных корпоративных механизмов |
| OpenHands | Self-hosted; MIT | Открытая платформа и изолированное выполнение | Больше эксплуатационных компонентов |

## Публичные референсы

- [Официальная документация Codex CLI](https://developers.openai.com/codex/cli).
- [Репозиторий, quickstart и лицензия](https://github.com/openai/codex).
- [Конфигурация Codex](https://developers.openai.com/codex/config-reference).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; официальный quickstart указан выше.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-codex-cli.md) | Пробовать Codex CLI | superseded |
| [0002](adr/0002-pilot.md) | Начать пилот Codex CLI для правок документации | accepted |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Документация Codex](https://developers.openai.com/codex/).
- [Исходный код](https://github.com/openai/codex).
