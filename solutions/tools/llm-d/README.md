---
title: llm-d
slug: llm-d
category: tools
status: candidate
tags: [technology-radar, ai-stack]
homepage: https://github.com/llm-d/llm-d
license: "Apache-2.0"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Стек распределённого inference LLM в Kubernetes.
---

# llm-d

## Что это

Стек распределённого inference LLM в Kubernetes. Назначение сверено с публичным репозиторием; лицензия указана по его метаданным, не является оценкой условий всех редакций.

## Какую проблему решает

Задача: обслуживание запросов несколькими inference-узлами. Без специализированного подхода остаётся вариант: отдельный model server.

## Как используем

Гипотеза пилота: обслуживание запросов несколькими inference-узлами. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-llm-d.md) | Пробовать llm-d | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [llm-d — первоисточник](https://github.com/llm-d/llm-d).
- [Thoughtworks Technology Radar, Vol. 35, позиция 64 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
