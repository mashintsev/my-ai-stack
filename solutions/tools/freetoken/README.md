---
title: FreeToken
slug: freetoken
category: tools
status: candidate
tags: [technology-radar, ai-stack]
homepage: https://github.com/FlashML-org/FreeToken
license: "Apache-2.0"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Inference крупных MoE-моделей на ограниченных ресурсах.
---

# FreeToken

## Что это

Inference крупных MoE-моделей на ограниченных ресурсах. Назначение сверено с публичным репозиторием; лицензия указана по его метаданным, не является оценкой условий всех редакций.

## Какую проблему решает

Задача: сравнение локального inference. Без специализированного подхода остаётся вариант: llama.cpp.

## Как используем

Гипотеза пилота: сравнение локального inference. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-freetoken.md) | Пробовать FreeToken | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [FreeToken — первоисточник](https://github.com/FlashML-org/FreeToken).
- [Thoughtworks Technology Radar, Vol. 35, позиция 92 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
