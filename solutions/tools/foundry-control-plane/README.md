---
title: Microsoft Foundry Control Plane
slug: foundry-control-plane
category: tools
status: candidate
tags: [agent-registry, inventory, governance, microsoft-foundry]
homepage: https://learn.microsoft.com/en-us/azure/foundry/control-plane/overview
license: Commercial platform feature
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Контур Microsoft Foundry для инвентаризации, наблюдаемости и управления агентами.
---

# Microsoft Foundry Control Plane

## Что это

Документация описывает список управляемых агентов, сведения об их размещении и источниках, а также управление агентами в масштабе организации.

## Какую проблему решает

Даёт администраторам общий список агентов и их размещений в инфраструктуре Microsoft.

## Как используем

Гипотеза пилота. Проверить видимость тестовых агентов из двух проектов, владельцев записей и доступ к метаданным по ролям.

## Альтернативы

- [LangSmith Agent Registry](../../tools/langsmith-agent-registry/README.md) — Реестр агентов и их окружений, связывающий трассы, оценки, развёртывания и оповещения.
- [Google Cloud Agent Registry](../../tools/google-agent-registry/README.md) — Управляемый реестр Google Cloud для поиска и инвентаризации агентов и инструментов.
- [Backstage](../../tools/backstage/README.md) — Портал разработчика с каталогом компонентов, владельцев и связей между системами.

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-foundry-control-plane.md) | Пробовать Microsoft Foundry Control Plane | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://learn.microsoft.com/en-us/azure/foundry/control-plane/overview).
- [Инвентаризация и управление агентами](https://learn.microsoft.com/en-us/azure/foundry/control-plane/how-to-manage-agents).
