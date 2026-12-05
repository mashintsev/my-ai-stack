---
title: OpenTelemetry
slug: opentelemetry
category: frameworks
status: candidate
tags: [observability, telemetry, traces, metrics, logs, aipdlc]
homepage: https://opentelemetry.io/
license: Apache-2.0
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Vendor-neutral стандарт, SDK и Collector для генерации и экспорта телеметрии агентной платформы.
---

# OpenTelemetry

## Что это

Open-source observability framework и toolkit для traces, metrics и logs:
спецификация, OTLP, semantic conventions, API/SDK, instrumentation и Collector.
Это не backend хранения и не система визуализации.

## Какую проблему решает

Проприетарные агенты и ручные форматы телеметрии связывают приложение с одним
observability-вендором. OpenTelemetry позволяет собирать данные один раз и менять
backend без повторной инструментации.

В примере Uber хуки агента отправляют события об использовании навыка с его
идентификатором, версией и способом активации. Эти события исключают текст
промптов и содержимое файлов. Поля описывают схему Uber. [Разбор статьи](../../../docs/sources/uber-optimizing-agent-skills.md).

## Рекомендация whitepaper

Раздел 5.2, с. 109, называет OpenTelemetry предпочтительным стандартом интеграции
и единым стандартом сбора телеметрии в рекомендованной открытой базе вместе с
Prometheus, Grafana и Jaeger.

## Как используем

Пока не используем. Возможный пилот — трейс агентной сессии со спанами вызова
модели, инструмента, политики и проверки, экспорт через Collector в открытый
backend.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение |
|---|---|---|---|
| **OpenTelemetry** | SDK / Collector self-hosted; Apache-2.0 | Vendor-neutral стандарт и широкая экосистема | Требует отдельные backend и проектирование атрибутов |
| Vendor APM agents | Managed / self-hosted; proprietary | Быстрый старт и глубокая интеграция с APM | Lock-in и стоимость |
| Elastic APM | Self-hosted / managed; разные условия компонентов | Связь трейсов с Elastic-стеком | Меньше нейтральность к backend |
| OpenCensus / OpenTracing | Legacy open-source | Исторические интеграции | Проекты заменены OpenTelemetry, новый выбор нецелесообразен |

## Публичные референсы

- [Что такое OpenTelemetry и чем не является](https://opentelemetry.io/docs/what-is-opentelemetry/).
- [Getting started](https://opentelemetry.io/docs/getting-started/).
- [Документация Collector](https://opentelemetry.io/docs/collector/).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; публичные руководства указаны выше.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-opentelemetry.md) | Пробовать OpenTelemetry | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [AI-Disrupt PDLC whitepaper, раздел 5.2, с. 109](https://aipdlc.ru/documents/ru/whitepaper_full_ru.pdf).
- [Репозиторий спецификации и лицензия](https://github.com/open-telemetry/opentelemetry-specification).
