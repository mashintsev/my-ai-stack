---
title: Daytona
slug: daytona
category: tools
status: candidate
tags: [sandbox, code-execution, filesystem, snapshots]
homepage: https://www.daytona.io/docs/en/sandboxes/
license: Commercial hosted runtime
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Программно управляемые среды запуска кода и инструментов для AI-агентов.
---

# Daytona

## Что это

Документация описывает управление командами, файлами и жизненным циклом sandbox. Поставщик перевёл текущую production-кодовую базу на закрытую модель. Исторический открытый репозиторий архивирован.

## Какую проблему решает

Позволяет заранее подготовить пользовательское окружение и повторять прогоны с одинаковым состоянием.

## Как используем

Гипотеза пилота. Создать тестовую среду, запустить набор проверок и измерить восстановление рабочего состояния и удаление артефактов.

## Альтернативы

- [E2B](../../tools/e2b/README.md) — Изолированные среды исполнения для приложений и агентов с SDK для команд и файлов.
- [LangSmith Sandboxes](../../tools/langsmith-sandboxes/README.md) — Управляемые изолированные среды для команд, файлов и исполнения кода агентами.
- [Amazon Bedrock AgentCore](../../orchestration/bedrock-agentcore/README.md) — Модульная инфраструктура AWS для запуска агентов, управления инструментами и изолированного исполнения.

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-daytona.md) | Пробовать Daytona | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://www.daytona.io/docs/en/sandboxes/).
- [Об изменении модели распространения](https://www.daytona.io/dotfiles/updates/daytona-is-going-closed-source).
- [Архив старого репозитория](https://github.com/daytonaio/daytona).
