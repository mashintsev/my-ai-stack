---
title: Portkey AI Gateway
slug: portkey
category: tools
status: candidate
tags: [llm-gateway, routing, fallback, guardrails]
homepage: https://github.com/Portkey-AI/gateway
license: MIT gateway core + commercial platform
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Шлюз моделей с единым API, fallback, ретраями и проверками запросов.
---

# Portkey AI Gateway

## Что это

Открытый gateway маршрутизирует обращения между провайдерами. Облачные функции и управление организациями рассматриваются отдельно от открытого репозитория.

## Какую проблему решает

Упрощает подключение нескольких моделей и обработку временного отказа одного провайдера.

## Как используем

Гипотеза пилота. Имитацией ошибки тестового endpoint проверить правила переключения и правильность атрибуции расходов.

## Альтернативы

- [LiteLLM](../../frameworks/litellm/README.md) — SDK и self-hosted AI Gateway для единого доступа к моделям, маршрутизации и учёта расходов.
- [LangSmith LLM Gateway](../../tools/langsmith-llm-gateway/README.md) — Шлюз вызовов моделей с маршрутизацией, политиками и трассировкой в LangSmith.
- [Kong AI Gateway](../../tools/kong-ai-gateway/README.md) — Шлюз моделей и агентных протоколов на платформе Kong с политиками и наблюдаемостью.

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-portkey.md) | Пробовать Portkey AI Gateway | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://github.com/Portkey-AI/gateway).
