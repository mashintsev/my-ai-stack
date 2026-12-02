---
title: Amazon Bedrock AgentCore
slug: bedrock-agentcore
category: orchestration
status: candidate
tags: [agent-runtime, aws, mcp, sandbox, governance]
homepage: https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html
license: Commercial managed service
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Модульная инфраструктура AWS для запуска агентов, управления инструментами и изолированного исполнения.
---

# Amazon Bedrock AgentCore

## Что это

Документированы Harness и Runtime, Gateway для инструментов, Memory, наблюдаемость и изолированные среды выполнения. Компоненты можно применять отдельно.

## Какую проблему решает

Позволяет использовать управляемый runtime, инструменты или исполнение кода отдельно в существующей инфраструктуре AWS.

## Как используем

Гипотеза пилота. Запустить тестовый агент, ограничить доступ к одному инструменту и проверить повторный вызов в имеющейся сессии.

## Альтернативы

- [LangSmith Agent Server](../../orchestration/langsmith-agent-server/README.md) — Runtime развёртывания агентов с API для потоков и запусков, persistence и streaming.
- [Managed Deep Agents](../../orchestration/managed-deep-agents/README.md) — Управляемый Deep Agents harness с инструментами, памятью, каналами и расписаниями.
- [Microsoft Foundry Agent Service](../../orchestration/foundry-agent-service/README.md) — Управляемая служба Microsoft для декларативных и размещаемых агентов и общих наборов инструментов.
- [Google Cloud Agent Runtime](../../orchestration/google-agent-runtime/README.md) — Управляемый runtime Gemini Enterprise Agent Platform для развёртывания и масштабирования агентов.

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-bedrock-agentcore.md) | Пробовать Amazon Bedrock AgentCore | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/what-is-bedrock-agentcore.html).
