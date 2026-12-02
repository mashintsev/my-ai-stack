---
title: Pydantic AI
slug: pydantic-ai
category: frameworks
status: candidate
tags: [agent-sdk, python, structured-output, type-safety]
homepage: https://github.com/pydantic/pydantic-ai
license: MIT
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Python-фреймворк агентов с типизированными результатами, зависимостями и инструментами.
---

# Pydantic AI

## Что это

Использует схемы Pydantic для результатов и аргументов. Приложение задаёт модель и зависимости инструментов. Подходит для агентного шага в типизированном приложении.

## Какую проблему решает

Упрощает передачу результата агента в код, который уже использует Python-схемы и валидацию.

## Как используем

Гипотеза пилота. Проверить обработку валидного и невалидного ответа при одинаковой задаче на двух поддерживаемых моделях.

## Альтернативы

- [LangChain](../../frameworks/langchain/README.md) — SDK для сборки агентов из модели, инструментов и middleware поверх LangGraph.
- [OpenAI Agents SDK](../../frameworks/openai-agents-sdk/README.md) — SDK для циклов агентов, инструментов, передачи задач между агентами и трассировки.
- [Google Agent Development Kit](../../frameworks/google-adk/README.md) — SDK Google для агентов, workflow и локальной отладки взаимодействий.

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-pydantic-ai.md) | Пробовать Pydantic AI | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://github.com/pydantic/pydantic-ai).
