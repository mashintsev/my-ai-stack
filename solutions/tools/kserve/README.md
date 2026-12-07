---
title: KServe
slug: kserve
category: tools
status: candidate
tags: [technology-radar, ai-stack]
homepage: https://github.com/kserve/kserve
license: "Apache-2.0"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Управление жизненным циклом сервисов модельного inference в Kubernetes.
---

# KServe

## Что это

Управление жизненным циклом сервисов модельного inference в Kubernetes. Назначение сверено с публичным репозиторием; лицензия указана по его метаданным, не является оценкой условий всех редакций.

## Какую проблему решает

Задача: Kubernetes serving, отдельные runtime моделей. Без специализированного подхода остаётся вариант: ручное развёртывание inference через Kubernetes.

## Как используем

Гипотеза пилота: Kubernetes serving, отдельные runtime моделей. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-kserve.md) | Пробовать KServe | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [KServe — первоисточник](https://github.com/kserve/kserve).
- [Thoughtworks Technology Radar, Vol. 35, позиция 48 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
