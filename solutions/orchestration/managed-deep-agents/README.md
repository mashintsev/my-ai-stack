---
title: Managed Deep Agents
slug: managed-deep-agents
category: orchestration
status: candidate
tags: [agent-harness, managed, langsmith, sandbox]
homepage: https://docs.langchain.com/langsmith/python/managed-deep-agents-overview
license: Commercial managed runtime
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Управляемый Deep Agents harness с инструментами, памятью, каналами и расписаниями.
---

# Managed Deep Agents

## Что это

Агент задаётся файлами проекта, инструкциями и инструментами. LangSmith управляет harness и исполнением на Agent Server. Документация указывает beta для Cloud и BYOC.

## Какую проблему решает

Сокращает объём собственной инфраструктуры для файлового агента, которому нужны состояние и фоновые запуски.

## Как используем

Гипотеза пилота. Развернуть файловый проект агента и проверить повторный запуск с сохранённым потоком и вызов разрешённого инструмента.

## Альтернативы

- [Amazon Bedrock AgentCore](../../orchestration/bedrock-agentcore/README.md) — Harness управляет агентным циклом и инструментами. Runtime и Gateway можно применять отдельно.
- [Microsoft Foundry Agent Service](../../orchestration/foundry-agent-service/README.md) — Управляемый prompt agent или размещаемый hosted agent.
- [Google Cloud Agent Runtime](../../orchestration/google-agent-runtime/README.md) — Управляемое размещение. Агентный цикл задаётся выбранным способом разработки.
- [Deep Agents](../../frameworks/deepagents/README.md) — Тот же открытый harness с самостоятельным выбором способа запуска.

Связи между компонентами и признаки распространённости альтернатив приведены
в [обзоре стека](../../../docs/langchain-stack.md).

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-managed-deep-agents.md) | Пробовать Managed Deep Agents | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://docs.langchain.com/langsmith/python/managed-deep-agents-overview).
- [Структура проекта](https://docs.langchain.com/langsmith/python/managed-deep-agents-project-structure).
- [Развёртывание](https://docs.langchain.com/langsmith/python/managed-deep-agents-deploy).

Внешний контекст: [Thoughtworks Technology Radar, Vol. 35](../../../docs/sources/thoughtworks-technology-radar-vol-35.md) — Managed agents runtime (Trial, № 15). Рекомендации автора не меняют наш статус или результаты.
