---
title: LiteLLM
slug: litellm
category: frameworks
status: candidate
tags: [llm-gateway, model-routing, cost-tracking, mcp, a2a, aipdlc]
homepage: https://docs.litellm.ai/
license: MIT (core), Commercial (enterprise)
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: SDK и self-hosted AI Gateway для единого доступа к моделям, маршрутизации и учёта расходов.
---

# LiteLLM

## Что это

Open-source Python SDK и self-hosted LLM Gateway с OpenAI-совместимым интерфейсом
для множества провайдеров. Поддерживает routing, fallback, virtual keys, budgets,
cost tracking и observability. Ядро вне enterprise-каталогов лицензируется MIT;
часть корпоративных функций отдельна.

## Какую проблему решает

Прямые SDK привязывают агентов к модели и затрудняют замену провайдера. Шлюз
централизует доступ, маршрутизацию и расходы, позволяя менять модели без переписи
агентной логики.

## Рекомендация whitepaper

Раздел 4.1, с. 72–73, указывает «LiteLLM или аналог» как единый интерфейс AI
Gateway в слое ИИ. Раздел 8.2, с. 139, рекомендует vendor-agnostic шлюзы как
архитектурный стандарт, но не доказывает преимущество конкретной реализации.

## Как используем

Пока не используем. Возможный пилот — два провайдера за одним endpoint, явные
fallback-политики, бюджеты и отключение логирования чувствительных payload.
Сравнить с конфигурацией без отдельного шлюза.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение |
|---|---|---|---|
| **LiteLLM** | SDK / self-hosted gateway; MIT core | Много провайдеров, routing и cost controls | Enterprise-функции отдельно, критичная точка платформы |
| Portkey | Managed / hybrid; commercial и open-source компоненты | Gateway, guardrails и observability | Зависимость от редакции и сервиса |
| Kong AI Gateway | Self-hosted / managed; commercial | Сочетание API Gateway и AI-политик | Стоимость и сложность платформы |
| OpenRouter | Hosted service; proprietary | Единый доступ ко многим моделям без своего шлюза | Внешняя передача запросов и зависимость от сервиса |

## Публичные референсы

- [Официальная документация и quickstart](https://docs.litellm.ai/docs/).
- [Proxy/Gateway quickstart](https://docs.litellm.ai/docs/proxy/quick_start).
- [Репозиторий и разграничение лицензий](https://github.com/BerriAI/litellm).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; публичные quickstart указаны выше.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-litellm.md) | Пробовать LiteLLM | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [AI-Disrupt PDLC whitepaper, разделы 4.1 и 8.2, с. 72–73 и 139](https://aipdlc.ru/documents/ru/whitepaper_full_ru.pdf).
- [Документация LiteLLM](https://docs.litellm.ai/).

Внешний контекст: [Thoughtworks Technology Radar, Vol. 35](../../../docs/sources/thoughtworks-technology-radar-vol-35.md) — LiteLLM (Trial, № 50). Рекомендации автора не меняют наш статус или результаты.
