---
title: Backstage
slug: backstage
category: tools
status: candidate
tags: [developer-portal, catalog, inventory, governance]
homepage: https://backstage.io/docs/features/software-catalog/
license: Apache-2.0
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Портал разработчика с каталогом компонентов, владельцев и связей между системами.
---

# Backstage

## Что это

Software Catalog хранит метаданные компонентов и отношений. Для учёта агентов можно согласовать модель сущностей и привязать владельцев через собственные метаданные.

## Какую проблему решает

Позволяет включить агентов в уже используемый каталог сервисов, команд и владельцев.

## Как используем

Гипотеза пилота. Выразить тестовых агентов, их сервисы и владельцев в каталоге и проверить обновление записей после изменения исходных метаданных.

## Альтернативы

- [LangSmith Agent Registry](../../tools/langsmith-agent-registry/README.md) — Реестр агентов и их окружений, связывающий трассы, оценки, развёртывания и оповещения.
- [Google Cloud Agent Registry](../../tools/google-agent-registry/README.md) — Управляемый реестр Google Cloud для поиска и инвентаризации агентов и инструментов.
- [Git](../../tools/git/README.md) — Распределённая система контроля версий для библиотеки паттернов и проверяемой истории изменений.

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-backstage.md) | Пробовать Backstage | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://backstage.io/docs/features/software-catalog/).
