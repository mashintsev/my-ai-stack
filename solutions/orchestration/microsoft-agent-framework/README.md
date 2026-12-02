---
title: Microsoft Agent Framework
slug: microsoft-agent-framework
category: orchestration
status: candidate
tags: [agent-framework, multi-agent, workflows, dotnet, python, opentelemetry]
homepage: https://learn.microsoft.com/en-us/agent-framework/overview/
license: MIT
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Открытый framework для agents и graph workflows на Python/.NET/Go с middleware, sessions и observability.
---

# Microsoft Agent Framework

## Что это

Открытый MIT framework для production agents и multi-agent workflows. Включает agents,
opinionated Harness Agent, functional/graph workflows и integrations. Поддерживает Python,
C#/.NET и Go, sessions, context providers, middleware, MCP, checkpoints, streaming,
human-in-the-loop и OpenTelemetry.

Это прямой преемник AutoGen и Semantic Kernel, для которых предоставляются migration guides.
Go SDK находится в public preview и не имеет полного feature parity с .NET: перед выбором
языка нужно сверить поддержку конкретных workflow, hosting и integration сценариев.
Отдельные hosted-функции Microsoft Foundry и сторонние model providers регулируются своими
условиями; MIT относится к framework, а не к используемым сервисам.

## Какую проблему решает

Объединяет одиночных агентов и явные процессы в одном API, оставляя выбор model provider.
Подходит командам, которым нужны enterprise middleware и typed workflows, особенно при
сочетании Python и .NET.

## Место в текущем стеке

[MCP](../../frameworks/model-context-protocol/) и
[A2A](../../frameworks/a2a-protocol/) обеспечивают interoperable границы,
[OpenTelemetry](../../frameworks/opentelemetry/) — наблюдаемость. [LangGraph](../langgraph/)
является Python-ориентированной альтернативой, [Temporal](../temporal/) — независимым
durable execution слоем. AutoGen и Semantic Kernel не добавляем как новые решения.

## Как используем

Пока не используем. Гипотеза — два детерминированных workflow-шага и один agent, checkpoint
перед ручным решением и OTel trace на весь путь. Сначала оценить стабильность выбранных
пакетов; экспериментальные AF Labs не включать в production-сценарий.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **Microsoft Agent Framework** | Library/self-hosted + Foundry; MIT | Python/.NET/Go, Harness, workflows, middleware и OTel | Преемник двух frameworks требует проверки API; hosted-функции отдельно |
| LangGraph | Embedded/self-hosted; MIT, commercial platform | Зрелая модель state graph и agent ecosystem | В первую очередь Python/JS; нет .NET API |
| CrewAI | Library/self-hosted + AMP; MIT core | Быстрые role-based Crews и Flows | Python-only и меньше typed enterprise middleware |
| Temporal | Self-hosted/Cloud; MIT server | Независимый durable execution и recovery | Agent abstractions и provider integrations собственные |
| OpenAI Agents SDK | Embedded SDK; MIT | Простой agent loop, handoffs и guardrails | Меньше multi-language и enterprise workflow возможностей |

## Публичные референсы

- [Официальный обзор, agents, harness и workflows](https://learn.microsoft.com/en-us/agent-framework/overview/).
- [Репозиторий, samples и migration guides](https://github.com/microsoft/agent-framework).
- [Go SDK](https://github.com/microsoft/agent-framework-go).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; официальный репозиторий содержит tutorials, workflows и hosting samples.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-microsoft-agent-framework.md) | Пробовать Microsoft Agent Framework | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Документация Microsoft Agent Framework](https://learn.microsoft.com/en-us/agent-framework/).
- [Исходный код и лицензия](https://github.com/microsoft/agent-framework).
