---
title: LangSmith Agent Server
slug: langsmith-agent-server
category: orchestration
status: candidate
tags: [agent-runtime, deployment, persistence, streaming]
homepage: https://docs.langchain.com/langsmith/deploy-overview
license: Commercial runtime
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Runtime развёртывания агентов с API для потоков и запусков, persistence и streaming.
---

# LangSmith Agent Server

## Что это

Раздел Deploy описывает Agent Server, ранее LangSmith Deployment. Сервер управляет ассистентами, threads и runs. Документация описывает Cloud, BYOC, собственную инфраструктуру и standalone-сервер.

## Какую проблему решает

Снижает объём серверного кода для управления сессиями, фоновыми задачами и потоковой выдачей результатов.

## Как используем

Гипотеза пилота. Проверить запуск фоновой задачи, отмену, продолжение сохранённой сессии и доставку событий клиенту после переподключения.

## Альтернативы

- [Amazon Bedrock AgentCore](../../orchestration/bedrock-agentcore/README.md) — Runtime для агентных сервисов на AWS с изолированными сессиями.
- [Google Cloud Agent Runtime](../../orchestration/google-agent-runtime/README.md) — Управляемое размещение и масштабирование в Google Cloud.
- [Microsoft Foundry Agent Service](../../orchestration/foundry-agent-service/README.md) — Развёртывание декларативных и hosted agents в Microsoft Foundry.
- [Temporal](../../orchestration/temporal/README.md) — Подходит, если требуется долговечное выполнение на своей инфраструктуре и команда готова реализовать клиентский API.

Связи между компонентами и признаки распространённости альтернатив приведены
в [обзоре стека](../../../docs/langchain-stack.md).

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-langsmith-agent-server.md) | Пробовать LangSmith Agent Server | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://docs.langchain.com/langsmith/deploy-overview).
- [API и модель исполнения](https://docs.langchain.com/langsmith/agent-server).
