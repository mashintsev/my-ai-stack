---
title: LangSmith Agent Registry
slug: langsmith-agent-registry
category: tools
status: candidate
tags: [agent-registry, governance, inventory, langsmith]
homepage: https://docs.langchain.com/langsmith/agent-registry
license: Commercial platform feature
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Реестр агентов и их окружений, связывающий трассы, оценки, развёртывания и оповещения.
---

# LangSmith Agent Registry

## Что это

Агент получает стабильный идентификатор. К записи можно привязать несколько окружений и трассы от агента, размещённого вне LangSmith.

## Какую проблему решает

Решает проблему разрозненного учёта агентов, их сред и связанных артефактов в нескольких командах.

## Как используем

Гипотеза пилота. Зарегистрировать внутренний и внешний тестовые агенты. Сверить поиск, стабильность идентификаторов и раздельную привязку тестовых и рабочих трасс.

## Альтернативы

- [Google Cloud Agent Registry](../../tools/google-agent-registry/README.md) — Отдельный реестр агентов и инструментов с обнаружением.
- [Backstage](../../tools/backstage/README.md) — Самостоятельный каталог компонентов и владельцев. Потребуются схема и интеграции с агентной телеметрией.
- [Microsoft Foundry Control Plane](../../tools/foundry-control-plane/README.md) — Инвентаризация агентов и governance в Microsoft Foundry.

Связи между компонентами и признаки распространённости альтернатив приведены
в [обзоре стека](../../../docs/langchain-stack.md).

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-langsmith-agent-registry.md) | Пробовать LangSmith Agent Registry | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://docs.langchain.com/langsmith/agent-registry).
