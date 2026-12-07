---
title: Devin CLI
slug: devin-cli
category: agents
status: candidate
tags: [coding-agent, cli, local-agent, asdlc, agent-harness]
homepage: https://docs.devin.ai/cli/index.md
license: Proprietary (коммерческий продукт)
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Локальный coding agent Cognition с терминальным интерфейсом и связью с облачными сессиями Devin.
---

# Devin CLI

## Что это

Devin CLI работает с локальными файлами и инструментами; общий harness используется Devin Local в Desktop. Документированы расширения skills, rules и плагины. Handoff в Cloud переносит выбранный контекст и Git-ветку; локальная работа не гарантирует локальный инференс.

## Какую проблему решает

Позволяет выполнять обычные правки в терминале без переключения на облачную UI.

## Как используем

Пока не испытывали. Гипотеза: Проверить только локальные обычные задачи с синтетическим репозиторием, без Cloud handoff, сравнить с Codex CLI. Собственных результатов нет.

## Альтернативы

[Codex CLI](../codex-cli/README.md), [Aider](../aider/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-devin-cli.md) | Сравнить на ограниченном пилоте | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Документация](https://docs.devin.ai/cli/index.md).
- [Дополнительный источник](https://docs.devin.ai/cli/handoff.md).
- [Продуктовый разбор Devin](../../../docs/products/devin.md).
