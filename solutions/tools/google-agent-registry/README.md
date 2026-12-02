---
title: Google Cloud Agent Registry
slug: google-agent-registry
category: tools
status: candidate
tags: [agent-registry, mcp, inventory, governance]
homepage: https://docs.cloud.google.com/agent-registry/overview
license: Commercial managed service
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Управляемый реестр Google Cloud для поиска и инвентаризации агентов и инструментов.
---

# Google Cloud Agent Registry

## Что это

Сервис хранит записи агентов и инструментов и позволяет находить доступные объекты. Права, интеграции и доступность проверяются в выбранном проекте Google Cloud.

## Какую проблему решает

Упрощает поиск доступного агента или инструмента и контроль сведений о нём в среде Google Cloud.

## Как используем

Гипотеза пилота. Зарегистрировать тестового агента и инструмент и проверить поиск и разграничение видимости для двух ролей.

## Альтернативы

- [LangSmith Agent Registry](../../tools/langsmith-agent-registry/README.md) — Реестр агентов и их окружений, связывающий трассы, оценки, развёртывания и оповещения.
- [Backstage](../../tools/backstage/README.md) — Портал разработчика с каталогом компонентов, владельцев и связей между системами.
- [Microsoft Foundry Control Plane](../../tools/foundry-control-plane/README.md) — Контур Microsoft Foundry для инвентаризации, наблюдаемости и управления агентами.

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-google-agent-registry.md) | Пробовать Google Cloud Agent Registry | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://docs.cloud.google.com/agent-registry/overview).
