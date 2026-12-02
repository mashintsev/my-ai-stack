---
title: LangSmith LLM Gateway
slug: langsmith-llm-gateway
category: tools
status: candidate
tags: [llm-gateway, routing, policy, tracing]
homepage: https://docs.langchain.com/langsmith/llm-gateway
license: Commercial platform feature
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Шлюз вызовов моделей с маршрутизацией, политиками и трассировкой в LangSmith.
---

# LangSmith LLM Gateway

## Что это

Сводит обращения к моделям к общей точке входа. Настройки организации определяют доступные маршруты и политики. Документация помечает компонент как beta.

## Какую проблему решает

Позволяет централизованно менять маршруты к моделям и применять одинаковые ограничения в нескольких приложениях.

## Как используем

Гипотеза пилота. Подключить два тестовых провайдера и сверить маршрутизацию, лимиты, поведение при ошибке провайдера и состав трасс.

## Альтернативы

- [LiteLLM](../../frameworks/litellm/README.md) — Прокси с выбором провайдеров и настройкой размещения.
- [Portkey AI Gateway](../../tools/portkey/README.md) — Модельная маршрутизация и fallback с открытым ядром gateway.
- [Kong AI Gateway](../../tools/kong-ai-gateway/README.md) — Шлюз для организаций с существующим Kong и централизованными политиками.
- [OpenRouter](../../frameworks/openrouter/README.md) — Хостинговый доступ к моделям с маршрутизацией. Граница контроля определяется условиями сервиса.
- [Langfuse](../../tools/langfuse/README.md) — AI Gateway и наблюдаемость в одной платформе.

Связи между компонентами и признаки распространённости альтернатив приведены
в [обзоре стека](../../../docs/langchain-stack.md).

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-langsmith-llm-gateway.md) | Пробовать LangSmith LLM Gateway | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://docs.langchain.com/langsmith/llm-gateway).
