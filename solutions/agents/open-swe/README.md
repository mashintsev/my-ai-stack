---
title: Open SWE
slug: open-swe
category: agents
status: candidate
tags: [coding-agent, asdlc, open-source, sandbox, pull-request, langgraph]
homepage: https://github.com/langchain-ai/open-swe
license: MIT
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Асинхронный агент LangChain для работы с задачами и PR. Текущая ветка проекта называется Robin.
---

# Open SWE

## Что это

LangChain представил Open SWE как открытый проект на основе Deep Agents и
LangGraph. Текущий README репозитория `langchain-ai/open-swe` описывает агент
под именем **Robin**. Он выполняет работу в изолированной среде, запускает
проверки, открывает или обновляет PR и реагирует на обратную связь.
[Первоначальный анонс Open SWE](https://www.langchain.com/blog/open-swe-an-open-source-framework-for-internal-coding-agents), [текущий репозиторий Robin](https://github.com/langchain-ai/open-swe).

## Какую проблему решает

Связывает входящую задачу, рабочую среду, выполнение и PR в одном процессе.
Штатное развёртывание текущей ветки запускает модельный цикл в [Managed Deep Agents](../../orchestration/managed-deep-agents/README.md).
При использовании другого runtime авторы предлагают адаптировать проект.
[Руководство по установке](https://github.com/langchain-ai/open-swe/blob/main/docs/INSTALLATION.md).

## Как используем

Гипотеза пилота — закрепить ревизию и проверить маршрут от GitHub issue до PR
на тестовом репозитории. В первую очередь изучить права GitHub App, передачу
контекста в модель и хранение трасс LangSmith. Для собственного runtime отдельно
оценить объём адаптации.

## Адаптация

См. [заметки об адаптации](adapted/README.md).

## Примеры

См. [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-open-swe.md) | Пробовать Open SWE | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений пока нет.

## Ссылки

- [Код, лицензия MIT и текущее состояние проекта](https://github.com/langchain-ai/open-swe).
- [Установка и зависимости Robin](https://github.com/langchain-ai/open-swe/blob/main/docs/INSTALLATION.md).
- [Историческое описание архитектуры Open SWE](https://www.langchain.com/blog/open-swe-an-open-source-framework-for-internal-coding-agents).
