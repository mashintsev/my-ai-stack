---
title: Jaeger
slug: jaeger
category: tools
status: candidate
tags: [distributed-tracing, observability, opentelemetry, debugging, aipdlc]
homepage: https://www.jaegertracing.io/
license: Apache-2.0
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Распределённая трассировка цепочек вызовов модели, инструментов, политик и проверок.
---

# Jaeger

## Что это

Open-source система distributed tracing для поиска задержек и ошибок в цепочках
вызовов. Принимает телеметрию из инструментированных сервисов и показывает трейсы;
не заменяет метрики и логи.

## Какую проблему решает

Одна агентная задача порождает цепочку модели, MCP, API и валидаторов. По одним
метрикам невозможно увидеть, где конкретный запрос задержался или завершился
ошибкой.

## Рекомендация whitepaper

Раздел 5.2, с. 109, включает Jaeger для распределённых трейсов в рекомендованную
открытую observability-базу внутри периметра.

## Как используем

Пока не используем. Возможный пилот — экспорт OpenTelemetry-трейсов одной сессии
с correlation ID задачи и ссылками на evidence bundle, без чувствительного
содержимого в спанах.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение |
|---|---|---|---|
| **Jaeger** | Self-hosted; Apache-2.0 | Зрелая распределённая трассировка и OpenTelemetry | Нужны отдельные метрики, логи и долгосрочное хранение |
| Grafana Tempo | Self-hosted; AGPLv3 | Тесная связь с Grafana и object storage | Меньше самостоятельного trace-analysis UI |
| Zipkin | Self-hosted; Apache-2.0 | Простая и давняя tracing-система | Меньше современных возможностей экосистемы |
| Commercial APM | Managed SaaS; proprietary | Сквозная аналитика и готовые интеграции | Стоимость и внешняя передача телеметрии |

## Публичные референсы

- [Официальная документация](https://www.jaegertracing.io/docs/).
- [Getting started](https://www.jaegertracing.io/docs/getting-started/).
- [Приём OpenTelemetry Protocol](https://www.jaegertracing.io/docs/latest/architecture/apis/).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; публичные руководства указаны выше.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-jaeger.md) | Пробовать Jaeger | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [AI-Disrupt PDLC whitepaper, раздел 5.2, с. 109](https://aipdlc.ru/documents/ru/whitepaper_full_ru.pdf).
- [Репозиторий и лицензия](https://github.com/jaegertracing/jaeger).
