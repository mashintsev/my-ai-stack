---
title: Kagent
slug: kagent
category: frameworks
status: candidate
tags: [technology-radar, ai-stack]
homepage: https://github.com/kagent-dev/kagent
license: "Apache-2.0"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Kubernetes-native framework для размещения агентов.
---

# Kagent

## Что это

Kubernetes-native framework для размещения агентов. Назначение сверено с публичным репозиторием; лицензия указана по его метаданным, не является оценкой условий всех редакций.

## Какую проблему решает

Задача: развёртывание агентных приложений декларативно. Без специализированного подхода остаётся вариант: самостоятельные Kubernetes deployments.

## Как используем

Гипотеза пилота: развёртывание агентных приложений декларативно. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-kagent.md) | Пробовать Kagent | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Kagent — первоисточник](https://github.com/kagent-dev/kagent).
- [Thoughtworks Technology Radar, Vol. 35, позиция 107 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
