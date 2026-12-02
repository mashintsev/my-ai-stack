---
id: ADR-claude-api-0001
title: Пробовать Claude API
status: proposed
date: 2026-11-25
supersedes:
superseded_by:
---

# ADR-claude-api-0001: Пробовать Claude API

## Контекст

Существующие Claude Code и Agent SDK решают задачи harness, но для собственного tool loop нужен
прямой model API. Messages API даёт такой доступ, оставляя состояние и инструменты приложению,
и требует отдельной оценки от agent runtime.

## Рассмотренные варианты

1. **Claude Messages API** — прямой доступ к модели; hosted inference и свой tool loop.
2. **Kimi / GLM / OpenAI API** — альтернативные модели и совместимые форматы.
3. **Ничего не менять** — продолжить использовать готовый harness без custom model integration.

## Решение

Предлагается пилот собственного минимального tool loop с одним зафиксированным Claude model ID.
Managed Agents и Claude Agent SDK не включать, чтобы не смешивать слои.

## Критерии успеха

- `task_success_rate` — не ниже существующей baseline-модели на одном eval set.
- `cost_per_task` и `tokens_per_task` — включают tool turns и reasoning.
- `human_interventions` — ошибки state/tool handling фиксируются отдельно от качества модели.
- Все tool-loop acceptance-тесты воспроизводятся; регион и data policy подтверждены.

## Последствия

- Плюсы: зрелые модели, прямой контроль состояния и отсутствие harness lock-in.
- Минусы / риски: собственный tool loop, внешний inference, лимиты и региональная доступность.
- Что нужно сделать: выбрать model ID, написать reference loop и подготовить evals.

## Пересмотр

После пилота, при смене модели или переходе от Messages API к managed runtime.
