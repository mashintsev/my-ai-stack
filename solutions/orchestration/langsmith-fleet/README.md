---
title: LangSmith Fleet
slug: langsmith-fleet
category: orchestration
status: candidate
tags: [no-code, agent-builder, automation, managed]
homepage: https://docs.langchain.com/langsmith/fleet
license: Commercial platform
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Конструктор и среда запуска агентов без кода с шаблонами, подключениями и расписаниями.
---

# LangSmith Fleet

## Что это

Пользователь создаёт агента из шаблона, связывает его с подключениями и запускает через доступные каналы. Для администрирования предусмотрены отдельные настройки рабочей области.

## Какую проблему решает

Подходит для повторяющихся операций, которые владелец процесса может описать и запустить через доступные подключения.

## Как используем

Гипотеза пилота. Собрать агента для классификации синтетических заявок. Проверить ручной запуск и запуск по расписанию с одним сервисным подключением.

## Альтернативы

- [Microsoft Copilot Studio](../../orchestration/copilot-studio/README.md) — Low-code агенты, коннекторы и публикация в экосистеме Microsoft.
- [Dify](../../orchestration/dify/README.md) — Визуальные агентные и RAG-процессы с самостоятельным размещением.
- [Langflow](../../orchestration/langflow/README.md) — Графовый конструктор для разработчиков и собственных компонентов.
- [n8n](../../orchestration/n8n/README.md) — Подходит, когда главное — интеграционная автоматизация и действия по триггерам.

Связи между компонентами и признаки распространённости альтернатив приведены
в [обзоре стека](../../../docs/langchain-stack.md).

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-langsmith-fleet.md) | Пробовать LangSmith Fleet | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://docs.langchain.com/langsmith/fleet).
