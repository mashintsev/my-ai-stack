---
title: VictoriaMetrics
slug: victoriametrics
category: tools
status: candidate
tags: [observability, metrics, timeseries, sre, self-hosted]
homepage: https://victoriametrics.com/
license: Apache-2.0 (OSS single-node и cluster); Enterprise отдельно
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Хранилище временных рядов для мониторинга и анализа метрик сервисов и AI-платформ.
---

# VictoriaMetrics

## Что это

VictoriaMetrics хранит и обслуживает запросы к временным рядам; документация описывает односерверный и кластерный варианты, интеграцию с Prometheus-совместимыми источниками и Grafana. В PSLC это компонент телеметрии, не самостоятельный AI-анализатор.

## Какую проблему решает

Длительное хранение и запросы к метрикам требуют контролируемых ресурсов и проверяемой совместимости с мониторингом.

## Как используем

Гипотеза: сравнить с Prometheus на одинаковом синтетическом наборе метрик по полноте, задержкам запросов и занимаемому объёму. Не переносить реальные данные без проверки. Собственных результатов нет.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-victoriametrics.md) | Проверить на пилоте | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Документация](https://docs.victoriametrics.com/victoriametrics/single-server-victoriametrics/).
- [Документация](https://docs.victoriametrics.com/victoriametrics/keyconcepts/).
- [Разбор источника](../../../docs/sources/ai-disrupt-pslc.md).

Внешний контекст: [Thoughtworks Technology Radar, Vol. 35](../../../docs/sources/thoughtworks-technology-radar-vol-35.md) — VictoriaMetrics (Adopt, № 46). Рекомендации автора не меняют наш статус или результаты.
