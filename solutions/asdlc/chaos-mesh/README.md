---
title: Chaos Mesh
slug: chaos-mesh
category: asdlc
status: candidate
tags: [technology-radar, ai-stack]
homepage: https://github.com/chaos-mesh/chaos-mesh
license: "Apache-2.0"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Управляемые эксперименты отказоустойчивости Kubernetes.
---

# Chaos Mesh

## Что это

Управляемые эксперименты отказоустойчивости Kubernetes. Назначение сверено с публичным репозиторием; лицензия указана по его метаданным, не является оценкой условий всех редакций.

## Какую проблему решает

Задача: проверка устойчивости тестовых AI-сервисов. Без специализированного подхода остаётся вариант: ручные сценарии отказа.

## Как используем

Гипотеза пилота: проверка устойчивости тестовых AI-сервисов. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-chaos-mesh.md) | Пробовать Chaos Mesh | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Chaos Mesh — первоисточник](https://github.com/chaos-mesh/chaos-mesh).
- [Thoughtworks Technology Radar, Vol. 35, позиция 75 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
