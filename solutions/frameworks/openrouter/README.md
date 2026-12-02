---
title: OpenRouter
slug: openrouter
category: frameworks
status: candidate
tags: [llm-gateway, model-routing, openai-compatible, fallbacks, managed]
homepage: https://openrouter.ai/docs
license: Proprietary service
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Managed model gateway с единым API, каталогом моделей, fallbacks и политиками маршрутизации.
---

# OpenRouter

## Что это

Managed API для доступа к большому каталогу AI models через единый endpoint. Поддерживает
HTTP API, Client SDK, Agent SDK и OpenAI-compatible интеграцию. Документация описывает
fallbacks и выбор маршрута по стоимости; для Business/Enterprise доступны отдельные
EU-варианты маршрутизации при соблюдении условий.

Это внешний proprietary сервис, а не self-hosted замена LiteLLM. Запросы и данные проходят
через OpenRouter и выбранных model providers. Доступность модели, регион обработки, retention
и стоимость нужно проверять для конкретного маршрута.

## Какую проблему решает

Уменьшает число отдельных provider integrations и позволяет менять модели без переписывания
приложения. Даёт быстрый способ сравнивать модели и настраивать fallback без эксплуатации
собственного gateway.

## Рекомендация презентации

На с. 14 презентации OpenRouter назван шлюзом к десяткам моделей в общем реестре. Это
подтверждает integration-сценарий, но не означает локальный inference: заявление презентации
о данных в периметре применимо только к отдельно настроенным локальным моделям.

## Как используем

Пока не используем. Гипотеза — сравнение нескольких моделей через LiteLLM или OpenAI SDK
с одинаковым eval set. Зафиксировать маршрут, стоимость, ошибки и data policy; не включать
автоматический fallback для задач, где смена provider недопустима.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **OpenRouter** | Managed; proprietary | Единый каталог, routing, fallbacks и OpenAI compatibility | Внешняя обработка, provider variance и зависимость от сервиса |
| LiteLLM | Self-hosted SDK/Gateway; MIT core + enterprise | Собственный routing, budgets и контроль инфраструктуры | Нужны эксплуатация и отдельные provider accounts |
| Hugging Face Inference Providers | Managed; proprietary service | Open models, HF token и выбор provider/policy | Внешний proxy; routing связан с OpenRouter |
| Прямые provider APIs | Managed/self-hosted зависит от provider | Минимум посредников и полный provider-specific API | Больше интеграций и собственный fallback |

## Публичные референсы

- [Quickstart и варианты API/SDK](https://openrouter.ai/docs/quickstart).
- [Каталог доступных моделей](https://openrouter.ai/models).
- [Официальная документация](https://openrouter.ai/docs).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; quickstart содержит HTTP, SDK и agent-сценарии.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-openrouter.md) | Пробовать OpenRouter | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Сайт OpenRouter](https://openrouter.ai/).
- [Документация](https://openrouter.ai/docs).
