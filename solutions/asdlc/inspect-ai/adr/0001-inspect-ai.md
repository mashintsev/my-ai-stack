---
id: ADR-inspect-ai-0001
title: Пробовать Inspect AI
status: proposed
date: 2026-11-25
supersedes:
superseded_by:
---

# ADR-inspect-ai-0001: Пробовать Inspect AI

## Контекст

Для coding и agent harness нужно оценивать траекторию, tools и итоговое состояние, а не только
текст. Простые assertions недостаточны, а собственный eval runtime потребует datasets,
sandboxes, scorers и transcript analysis.

## Рассмотренные варианты

1. **Inspect AI** — программируемые agent evals и sandboxes; больше инфраструктуры.
2. **promptfoo / DeepEval** — более лёгкий declarative или metric-oriented старт.
3. **Ничего не менять** — ограничиться integration tests и ручным review.

## Решение

Предлагается пилот на небольшом coding fixture с Docker sandbox и детерминированными tests.
Сначала воспроизвести official example, затем сравнить два harness на одном dataset.

## Критерии успеха

- `task_success_rate` — вычисляется по независимым acceptance tests для каждого harness.
- `cost_per_task` и `tokens_per_task` — фиксируются для всех прогонов.
- `human_interventions` — анализируется по transcripts без доступа к закрытым данным.
- Все sandbox limits проходят негативные тесты; известные regressions обнаруживаются suite.

## Последствия

- Плюсы: MIT, agent trajectories, external agents, готовые evals и расширяемость.
- Минусы / риски: sandbox operations, judge variance, стоимость и сложность datasets.
- Что нужно сделать: определить fixture, limits, scorer и порог воспроизводимости.

## Пересмотр

После сравнительного пилота или при изменении sandbox/security архитектуры.
