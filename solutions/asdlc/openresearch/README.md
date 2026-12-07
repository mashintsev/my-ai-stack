---
title: OpenResearch CLI (orx)
slug: openresearch
category: asdlc
status: candidate
tags: [technology-radar, ai-stack]
homepage: https://github.com/alphaXiv/OpenResearch
license: "MIT"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Воспроизводимые параллельные эксперименты в отдельных worktree.
---

# OpenResearch CLI (orx)

## Что это

Воспроизводимые параллельные эксперименты в отдельных worktree. Назначение сверено с публичным репозиторием; лицензия указана по его метаданным, не является оценкой условий всех редакций.

## Какую проблему решает

Задача: сравнение вариантов на безопасных синтетических задачах. Без специализированного подхода остаётся вариант: ручные эксперименты.

## Как используем

Гипотеза пилота: сравнение вариантов на безопасных синтетических задачах. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-openresearch.md) | Пробовать OpenResearch CLI (orx) | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [OpenResearch CLI (orx) — первоисточник](https://github.com/alphaXiv/OpenResearch).
- [Thoughtworks Technology Radar, Vol. 35, позиция 98 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
