---
title: Kimi
slug: kimi
category: tools
status: candidate
tags: [llm, multimodal, long-context, coding-agent, openai-compatible]
homepage: https://platform.moonshot.ai/docs
license: Proprietary API; model-specific open-weight licenses
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Семейство Kimi с hosted K3.1 Pro, 1M контекстом, multimodal input и OpenAI/Anthropic-совместимыми API.
---

# Kimi

## Что это

Семейство LLM и multimodal моделей Moonshot AI. Текущий hosted Kimi K3.1 Pro доступен через
Chat Completions, Responses и Messages API, поддерживает 1M-token context, native visual
understanding, tool calling и reasoning effort. API совместим с OpenAI и Anthropic SDK.

Open-weight модели Kimi существуют отдельно, но их веса, лицензии и требования inference
зависят от конкретного релиза. Нельзя переносить открытость одной модели на hosted K3.1 Pro
или всё семейство. Для production-пилота необходимо зафиксировать model ID и условия API.

## Какую проблему решает

Даёт длинный контекст и multimodal/agent capabilities для coding, knowledge work и reasoning.
OpenAI/Anthropic-совместимые форматы упрощают подключение к существующим harness без отдельного
SDK, а отдельные open-weight релизы дают варианты для собственного inference.

## Рекомендация презентации

Kimi упомянут на с. 3 как сменная модель и включён в реестр провайдеров на с. 14.
Презентация не фиксирует версию. В карточке текущий K3.1 Pro описан по официальной документации,
а не приписан презентации задним числом.

## Как используем

Пока не используем. Гипотеза — сравнение K3.1 Pro с текущими coding/reasoning моделями на
едином eval set через Messages или Responses API. Проверить доступность в регионе, data policy,
реальную стоимость длинного контекста и устойчивость tool calling.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **Kimi** | Hosted API; proprietary; отдельные open-weight релизы | K3.1 Pro 1M, multimodal и два совместимых API-формата | Внешний API; лицензии и self-host зависят от версии |
| Claude API | Managed/cloud; proprietary | Зрелые agent/coding модели и Messages API | Региональные, ценовые и provider ограничения |
| GLM | Hosted и отдельные open weights; зависит от модели | Длинный контекст и self-hosted варианты | Различия версий, tooling и доступности |
| DeepSeek | Hosted API и отдельные open weights | Coding/reasoning варианты и open ecosystem | Не все версии открыты; качество зависит от deployment |
| OpenRouter | Managed gateway; proprietary | Доступ к Kimi и другим моделям через один маршрут | Дополнительный посредник и provider variance |

## Публичные референсы

- [Kimi API quickstart](https://platform.moonshot.ai/docs).
- [Актуальный список моделей](https://platform.moonshot.ai/docs/models).
- [Kimi K3.1 Pro: возможности и вызовы](https://platform.moonshot.ai/docs/guide/kimi-k3-1-pro-quickstart).
- [Официальные open-source проекты Moonshot AI](https://github.com/MoonshotAI).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; quickstart содержит OpenAI и Anthropic-совместимые вызовы.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-kimi.md) | Пробовать Kimi | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Kimi API Platform](https://platform.moonshot.ai/docs).
- [Модели и цены](https://platform.moonshot.ai/docs/pricing/chat).
