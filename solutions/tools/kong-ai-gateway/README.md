---
title: Kong AI Gateway
slug: kong-ai-gateway
category: tools
status: candidate
tags: [llm-gateway, mcp, policy, routing]
homepage: https://developer.konghq.com/ai-gateway/
license: Commercial AI Gateway features
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Шлюз моделей и агентных протоколов на платформе Kong с политиками и наблюдаемостью.
---

# Kong AI Gateway

## Что это

Продукт охватывает доступ к моделям, MCP и A2A. Возможности зависят от плагинов, версии и редакции Kong Gateway и Konnect.

## Какую проблему решает

Позволяет применять сетевые политики и ограничения к модельным и инструментальным вызовам в инфраструктуре Kong.

## Как используем

Гипотеза пилота. В тестовой среде проверить отказ по политике для модельного маршрута и проксирование разрешённого MCP-вызова.

## Альтернативы

- [Portkey AI Gateway](../../tools/portkey/README.md) — Шлюз моделей с единым API, fallback, ретраями и проверками запросов.
- [LangSmith Tool Gateway](../../tools/langsmith-tool-gateway/README.md) — Управляемая точка доступа к инструментам MCP с учётными данными, политиками и аудитом.
- [LiteLLM](../../frameworks/litellm/README.md) — SDK и self-hosted AI Gateway для единого доступа к моделям, маршрутизации и учёта расходов.

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-kong-ai-gateway.md) | Пробовать Kong AI Gateway | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://developer.konghq.com/ai-gateway/).
