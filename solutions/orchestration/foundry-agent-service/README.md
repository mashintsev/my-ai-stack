---
title: Microsoft Foundry Agent Service
slug: foundry-agent-service
category: orchestration
status: candidate
tags: [agent-runtime, microsoft-foundry, deployment, mcp]
homepage: https://learn.microsoft.com/en-us/azure/foundry/agents/overview
license: Commercial managed service
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Управляемая служба Microsoft для декларативных и размещаемых агентов и общих наборов инструментов.
---

# Microsoft Foundry Agent Service

## Что это

Поддерживает prompt agents и hosted agents. Toolboxes дают общий управляемый MCP endpoint с аутентификацией. Регистрация и инвентаризация относятся к соседнему Foundry Control Plane.

## Какую проблему решает

Объединяет развёртывание агента и доступ к общему набору инструментов в инфраструктуре Microsoft.

## Как используем

Гипотеза пилота. Проверить развёртывание тестового агента с одной ролью и один общий инструмент через Toolbox.

## Альтернативы

- [Amazon Bedrock AgentCore](../../orchestration/bedrock-agentcore/README.md) — Модульная инфраструктура AWS для запуска агентов, управления инструментами и изолированного исполнения.
- [Google Cloud Agent Runtime](../../orchestration/google-agent-runtime/README.md) — Управляемый runtime Gemini Enterprise Agent Platform для развёртывания и масштабирования агентов.
- [LangSmith Agent Server](../../orchestration/langsmith-agent-server/README.md) — Runtime развёртывания агентов с API для потоков и запусков, persistence и streaming.

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-foundry-agent-service.md) | Пробовать Microsoft Foundry Agent Service | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://learn.microsoft.com/en-us/azure/foundry/agents/overview).
