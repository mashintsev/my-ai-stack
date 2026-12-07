---
title: Agent Package Manager (APM)
slug: agent-package-manager
category: tools
status: candidate
tags: [technology-radar, ai-stack]
homepage: https://github.com/microsoft/apm
license: "Apache-2.0"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Менеджер зависимостей конфигурации агентов.
---

# Agent Package Manager (APM)

## Что это

Менеджер зависимостей конфигурации агентов. Назначение сверено с публичным репозиторием; лицензия указана по его метаданным, не является оценкой условий всех редакций.

## Какую проблему решает

Задача: версионирование и воспроизводимая установка навыков. Без специализированного подхода остаётся вариант: Git и ручная установка.

## Как используем

Гипотеза пилота: версионирование и воспроизводимая установка навыков. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-agent-package-manager.md) | Пробовать Agent Package Manager (APM) | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Agent Package Manager (APM) — первоисточник](https://github.com/microsoft/apm).
- [Thoughtworks Technology Radar, Vol. 35, позиция 72 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
