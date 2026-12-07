---
title: Devin Desktop
slug: devin-desktop
category: tools
status: candidate
tags: [ide, coding-agent, local-agent, agent-ui, windsurf]
homepage: https://docs.devin.ai/desktop/devin-desktop-faq.md
license: Proprietary (коммерческий продукт)
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: IDE (бывший Windsurf) с локальным агентом и интерфейсом управления локальными и облачными сессиями.
---

# Devin Desktop

## Что это

Devin Desktop — переименованный 2 июня 2026 г. Windsurf IDE. Редактор сохранён; Agent Command Center отображает локальные и облачные сессии. Devin Local использует общий harness с Devin CLI. Поддержка конкретных функций зависит от плана.

## Какую проблему решает

Разработчику нужен один интерфейс для локальной работы и контроля результата облачной задачи.

## Как используем

Пока не испытывали. Гипотеза: Сравнить на синтетическом проекте с существующей IDE по времени и качеству обычной правки, не подключая рабочие репозитории. Собственных результатов нет.

## Альтернативы

[Cursor](../cursor/README.md) — другая AI IDE; [Codex CLI](../../agents/codex-cli/README.md) — локальный агент без IDE.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-devin-desktop.md) | Сравнить на ограниченном пилоте | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Документация](https://docs.devin.ai/desktop/devin-desktop-faq.md).
- [Дополнительный источник](https://docs.devin.ai/desktop/agent-command-center.md).
- [Продуктовый разбор Devin](../../../docs/products/devin.md).
