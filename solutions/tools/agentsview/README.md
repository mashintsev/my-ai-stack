---
title: AgentsView
slug: agentsview
category: tools
status: candidate
tags: [technology-radar, ai-stack]
homepage: https://github.com/kenn-io/agentsview
license: "MIT"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Локальный поиск и аналитика истории сессий coding agents.
---

# AgentsView

## Что это

Локальный поиск и аналитика истории сессий coding agents. Назначение сверено с официальным источником; условия всех коммерческих редакций и использования SDK требуют отдельной проверки.

## Какую проблему решает

Задача: профилирование контекста и проверка расхода токенов. Без специализированного подхода остаётся вариант: CCBoard.

## Как используем

Гипотеза пилота: профилирование контекста и проверка расхода токенов. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-agentsview.md) | Пробовать AgentsView | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [AgentsView — первоисточник](https://github.com/kenn-io/agentsview).
- [Thoughtworks Technology Radar, Vol. 35, позиция 87 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
