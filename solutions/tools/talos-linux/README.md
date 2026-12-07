---
title: Talos Linux
slug: talos-linux
category: tools
status: candidate
tags: [technology-radar, ai-stack]
homepage: https://github.com/siderolabs/talos
license: "MPL-2.0"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Декларативная неизменяемая ОС для узлов Kubernetes.
---

# Talos Linux

## Что это

Декларативная неизменяемая ОС для узлов Kubernetes. Назначение сверено с публичным репозиторием; лицензия указана по его метаданным, не является оценкой условий всех редакций.

## Какую проблему решает

Задача: эксплуатация узлов inference. Без специализированного подхода остаётся вариант: обычный Linux.

## Как используем

Гипотеза пилота: эксплуатация узлов inference. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-talos-linux.md) | Пробовать Talos Linux | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Talos Linux — первоисточник](https://github.com/siderolabs/talos).
- [Thoughtworks Technology Radar, Vol. 35, позиция 53 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
