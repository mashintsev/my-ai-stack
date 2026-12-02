---
title: Google Cloud Agent Runtime
slug: google-agent-runtime
category: orchestration
status: candidate
tags: [agent-runtime, google-cloud, deployment, scaling]
homepage: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime
license: Commercial managed service
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Управляемый runtime Gemini Enterprise Agent Platform для развёртывания и масштабирования агентов.
---

# Google Cloud Agent Runtime

## Что это

Текущая документация размещения использует имя Agent Runtime. Для исторического адреса Vertex AI Agent Engine действует перенаправление на актуальную документацию.

## Какую проблему решает

Снимает с приложения часть задач по размещению и масштабированию агентных сервисов в Google Cloud.

## Как используем

Гипотеза пилота. Развернуть синтетического агента и проверить продолжение сессии, возвращение результата и связь вызова с журналом.

## Альтернативы

- [Amazon Bedrock AgentCore](../../orchestration/bedrock-agentcore/README.md) — Модульная инфраструктура AWS для запуска агентов, управления инструментами и изолированного исполнения.
- [LangSmith Agent Server](../../orchestration/langsmith-agent-server/README.md) — Runtime развёртывания агентов с API для потоков и запусков, persistence и streaming.
- [Microsoft Foundry Agent Service](../../orchestration/foundry-agent-service/README.md) — Управляемая служба Microsoft для декларативных и размещаемых агентов и общих наборов инструментов.

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-google-agent-runtime.md) | Пробовать Google Cloud Agent Runtime | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime).
