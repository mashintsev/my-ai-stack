---
title: Docker MCP Gateway
slug: docker-mcp-gateway
category: tools
status: candidate
tags: [mcp, tool-gateway, containers, credentials]
homepage: https://docs.docker.com/ai/mcp-catalog-and-toolkit/mcp-gateway/
license: MIT gateway core + commercial governance
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Прокси Docker для управления MCP-серверами, их профилями и учётными данными.
---

# Docker MCP Gateway

## Что это

Gateway управляет конфигурацией, жизненным циклом и маршрутизацией контейнерных MCP-серверов. Условия доступности централизованной Docker AI Governance изложены отдельно.

## Какую проблему решает

Заменяет отдельную настройку каждого MCP-клиента общими профилями серверов.

## Как используем

Гипотеза пилота. Проверить профиль из двух контейнерных MCP-серверов и воспроизвести одинаковый набор доступных инструментов для двух клиентов.

## Альтернативы

- [LangSmith Tool Gateway](../../tools/langsmith-tool-gateway/README.md) — Управляемая точка доступа к инструментам MCP с учётными данными, политиками и аудитом.
- [Kong AI Gateway](../../tools/kong-ai-gateway/README.md) — Шлюз моделей и агентных протоколов на платформе Kong с политиками и наблюдаемостью.
- [Amazon Bedrock AgentCore](../../orchestration/bedrock-agentcore/README.md) — Модульная инфраструктура AWS для запуска агентов, управления инструментами и изолированного исполнения.

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-docker-mcp-gateway.md) | Пробовать Docker MCP Gateway | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://docs.docker.com/ai/mcp-catalog-and-toolkit/mcp-gateway/).
- [Исходный код gateway](https://github.com/docker/mcp-gateway).
