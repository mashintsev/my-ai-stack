---
title: LangSmith Tool Gateway
slug: langsmith-tool-gateway
category: tools
status: candidate
tags: [mcp, tool-gateway, credentials, audit]
homepage: https://docs.langchain.com/langsmith/tool-gateway
license: Commercial platform feature
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Управляемая точка доступа к инструментам MCP с учётными данными, политиками и аудитом.
---

# LangSmith Tool Gateway

## Что это

Объединяет подключения и MCP-инструменты в наборы, применяет политики к вызовам и ведёт аудит. Документация помечает компонент как beta.

## Какую проблему решает

Упрощает управление доступом нескольких агентов к одним инструментам и трассировку решений политик.

## Как используем

Гипотеза пилота. Подключить два тестовых MCP-сервера и сверить разделение полномочий двух ролей, отказ по политике и след в аудите.

## Альтернативы

- [Docker MCP Gateway](../../tools/docker-mcp-gateway/README.md) — Профили и управление контейнерными MCP-серверами. Проверить доступность корпоративного слоя.
- [Amazon Bedrock AgentCore](../../orchestration/bedrock-agentcore/README.md) — AgentCore Gateway связывает инструменты и доступ в AWS.
- [Kong AI Gateway](../../tools/kong-ai-gateway/README.md) — Проксирование и политики для MCP. Сверить возможности выбранных плагинов.
- [Microsoft Foundry Agent Service](../../orchestration/foundry-agent-service/README.md) — Toolboxes дают управляемый MCP endpoint под экосистему Foundry.

Связи между компонентами и признаки распространённости альтернатив приведены
в [обзоре стека](../../../docs/langchain-stack.md).

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-langsmith-tool-gateway.md) | Пробовать LangSmith Tool Gateway | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://docs.langchain.com/langsmith/tool-gateway).
- [Трассировка и аудит](https://docs.langchain.com/langsmith/tool-gateway-traces).
