---
title: Grafana
slug: grafana
category: tools
status: candidate
tags: [observability, dashboards, alerting, metrics, aipdlc]
homepage: https://grafana.com/
license: AGPL-3.0-only
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Панели, запросы и оповещения для метрик PDLC и телеметрии агентной платформы.
---

# Grafana

## Что это

Open-source система визуализации и alerting для метрик, логов и трейсов из разных
источников. Grafana OSS распространяется по AGPLv3; Enterprise и Cloud добавляют
коммерческие возможности.

## Какую проблему решает

Метрики стоимости, качества, автономии и зрелости PDLC распределены по системам.
Grafana объединяет их в эксплуатационные панели без смены backend хранения.

## Рекомендация whitepaper

Раздел 4.1, с. 72–73, предлагает Grafana для панелей индекса зрелости, темпа
реализации/валидации и cost-to-outcome. Раздел 5.2, с. 109, включает Grafana в
рекомендованную открытую observability-базу внутри периметра.

## Как используем

Пока не используем. Возможный пилот — панель на Prometheus-метриках агентных
сессий и оповещения с разделением критичности. Не подменять определением метрик
их визуализацией.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение |
|---|---|---|---|
| **Grafana** | Self-hosted / Cloud; AGPLv3 OSS | Множество источников, панели и alerting | AGPL и enterprise-различия, настройка прав доступа |
| Kibana | Self-hosted / managed; Elastic License и commercial | Глубокая интеграция с логами Elasticsearch | Сильнее привязка к Elastic-стеку |
| Perses | Self-hosted; Apache-2.0 | Открытые dashboards-as-code для Prometheus | Меньше зрелая экосистема |
| Datadog | Managed SaaS; proprietary | Интегрированная наблюдаемость и готовые панели | Стоимость, облачная передача данных |

## Публичные референсы

- [Официальный обзор OSS и Enterprise](https://grafana.com/docs/grafana/latest/).
- [Создание первой панели](https://grafana.com/docs/grafana/latest/getting-started/).
- [Dashboards as code](https://grafana.com/docs/grafana/latest/administration/provisioning/).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; публичные руководства указаны выше.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-grafana.md) | Пробовать Grafana | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [AI-Disrupt PDLC whitepaper, разделы 4.1 и 5.2, с. 72–73 и 109](https://aipdlc.ru/documents/ru/whitepaper_full_ru.pdf).
- [Репозиторий и лицензия](https://github.com/grafana/grafana).
