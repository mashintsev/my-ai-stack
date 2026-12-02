---
id: ADR-crewai-0001
title: Пробовать CrewAI
status: proposed
date: 2026-11-25
supersedes:
superseded_by:
---

# ADR-crewai-0001: Пробовать CrewAI

## Контекст

Для исследовательских процессов нужен быстрый способ сочетать роли агентов и явный workflow.
Низкоуровневый graph требует больше кода, а автономная команда без Flow увеличивает
непредсказуемость и стоимость координации.

## Рассмотренные варианты

1. **CrewAI** — высокоуровневые Crews и детерминированные Flows; AMP отдельно.
2. **LangGraph / Microsoft Agent Framework** — больше контроля и infrastructure choices.
3. **Ничего не менять** — один агент с последовательными prompts.

## Решение

Предлагается Flow-first пилот с одной небольшой Crew и обязательным human review.
Сравнить с single-agent baseline, а не с заранее выбранной multi-agent архитектурой.

## Критерии успеха

- `task_success_rate` — выше single-agent baseline на задачах, где разделение ролей обосновано.
- `human_interventions` — измерено для review и ошибок делегирования.
- `cost_per_task` и `tokens_per_task` — включают все межагентные вызовы.
- Детерминированные вход/выход и human gate воспроизводятся на всём тестовом наборе.

## Последствия

- Плюсы: быстрый Python-старт, Crews + Flows, MIT и публичные examples.
- Минусы / риски: делегирование, телеметрия, vendor features AMP и стоимость координации.
- Что нужно сделать: настроить telemetry policy, ограничить роли и подготовить baseline.

## Пересмотр

После пилота; прекратить multi-agent сценарий, если он не превосходит single-agent baseline.
