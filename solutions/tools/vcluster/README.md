---
title: vCluster
slug: vcluster
category: tools
status: candidate
tags: [technology-radar, ai-stack]
homepage: https://github.com/loft-sh/vcluster
license: "Apache-2.0"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Виртуальные control plane Kubernetes для разделения сред.
---

# vCluster

## Что это

Виртуальные control plane Kubernetes для разделения сред. Назначение сверено с публичным репозиторием; лицензия указана по его метаданным, не является оценкой условий всех редакций.

## Какую проблему решает

Задача: раздельные среды пилотов AI. Без специализированного подхода остаётся вариант: отдельные кластеры.

## Как используем

Гипотеза пилота: раздельные среды пилотов AI. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-vcluster.md) | Пробовать vCluster | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [vCluster — первоисточник](https://github.com/loft-sh/vcluster).
- [Thoughtworks Technology Radar, Vol. 35, позиция 55 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
