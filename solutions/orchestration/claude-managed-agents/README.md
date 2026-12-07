---
title: Claude Managed Agents
slug: claude-managed-agents
category: orchestration
status: candidate
tags: [technology-radar, ai-stack]
homepage: https://platform.claude.com/docs/en/managed-agents/overview
license: "Коммерческая служба Anthropic"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Управляемое исполнение пользовательских агентов Anthropic.
---

# Claude Managed Agents

## Что это

Управляемое исполнение пользовательских агентов Anthropic. Назначение сверено с официальным источником; условия всех коммерческих редакций и использования SDK требуют отдельной проверки.

## Какую проблему решает

Задача: сравнение размещаемого runtime для анализа синтетических документов. Без специализированного подхода остаётся вариант: Claude Agent SDK на собственном хосте.

## Как используем

Гипотеза пилота: сравнение размещаемого runtime для анализа синтетических документов. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-claude-managed-agents.md) | Пробовать Claude Managed Agents | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Claude Managed Agents — первоисточник](https://platform.claude.com/docs/en/managed-agents/overview).
- [Thoughtworks Technology Radar, Vol. 35, позиция 61 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
