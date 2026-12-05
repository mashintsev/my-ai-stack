---
title: CybeDefend
slug: cybedefend
category: asdlc
status: candidate
tags: [appsec, sarif, security-review, sast, sca, ci-cd, mcp]
homepage: https://www.cybedefend.com/
license: AGPL-3.0 Community, коммерческие Cloud и VibeDefend
version_tested:
added: 2026-12-05
review_by: 2027-03-05
summary: Платформа AppSec для агрегации статических проверок, отслеживания исправлений и командных политик.
---

# CybeDefend

## Что это

Community — открытая самостоятельно размещаемая платформа с SARIF, dashboard, правилами и историей замечаний. Cloud добавляет управляемые проверки и AI-функции. VibeDefend предоставляет интеграцию с кодовыми агентами. [Продуктовый разбор](../../../docs/products/cybedefend.md), [открытый репозиторий](https://github.com/CybeDefend/cybedefend).

## Какую проблему решает

Сводит отчёты инструментов в единый учёт, помогает сопоставить результаты по веткам и отслеживать исправления. Для команды важны переносимость отчётов, точность статусов и доступность результатов в CI.

## Как используем

Пока не используем. Гипотеза — импорт заранее подготовленных синтетических SARIF-отчётов, проверка дубликатов, истории статусов и доступа к отчётности. Сравнить с существующим CI, Snyk и SonarQube.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-cybedefend.md) | Проверить консолидацию отчётов AppSec | proposed |

## Результаты

Собственных измерений нет. См. [results.md](results.md).

## Ссылки

- [Community](https://www.cybedefend.com/en/open-source).
- [Планы](https://www.cybedefend.com/en/pricing).
