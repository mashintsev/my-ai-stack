---
title: Prometheus
slug: prometheus
category: tools
status: candidate
tags: [metrics, monitoring, alerting, timeseries, aipdlc]
homepage: https://prometheus.io/
license: Apache-2.0
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Система сбора и хранения временных рядов, PromQL и оповещений для агентной инфраструктуры.
---

# Prometheus

## Что это

Open-source monitoring и alerting toolkit с многомерной моделью временных рядов,
pull-сбором по HTTP, PromQL, service discovery и Alertmanager. Проект CNCF.

## Какую проблему решает

Агентной платформе нужны числовые метрики стоимости, задержек, ошибок, вызовов
инструментов и срабатываний политик. Prometheus собирает их в запросную модель без
внешнего облачного backend.

## Рекомендация whitepaper

Раздел 5.2, с. 109, включает Prometheus для метрик в рекомендованную открытую
observability-базу внутри периметра. Whitepaper отдельно предупреждает, что метрики
не заменяют проверку результата.

## Как используем

Пока не используем. Возможный пилот — экспорт ограниченного набора метрик сессий,
записи recording rules и оповещения. Не помещать prompt, код или персональные
данные в labels.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение |
|---|---|---|---|
| **Prometheus** | Self-hosted; Apache-2.0 | Зрелая модель метрик, PromQL, alerting | Локальное хранение не является долгосрочным distributed storage |
| VictoriaMetrics | Self-hosted / managed; open-source и commercial | Совместимость и эффективное долгосрочное хранение | Дополнительный backend и различия редакций |
| Thanos | Self-hosted; Apache-2.0 | Глобальные запросы и object storage поверх Prometheus | Больше компонентов и эксплуатации |
| InfluxDB | Self-hosted / Cloud; разные лицензии по редакции | Time-series engine и ingest-экосистема | Другой query/operational model |

## Публичные референсы

- [Официальный обзор и границы применимости](https://prometheus.io/docs/introduction/overview/).
- [Getting started](https://prometheus.io/docs/introduction/first_steps/).
- [Практика работы с labels](https://prometheus.io/docs/practices/naming/).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; публичные руководства указаны выше.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-prometheus.md) | Пробовать Prometheus | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [AI-Disrupt PDLC whitepaper, раздел 5.2, с. 109](https://aipdlc.ru/documents/ru/whitepaper_full_ru.pdf).
- [Репозиторий и лицензия](https://github.com/prometheus/prometheus).
