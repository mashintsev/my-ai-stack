---
id: ADR-microsoft-agent-framework-0001
title: Пробовать Microsoft Agent Framework
status: proposed
date: 2026-11-25
supersedes:
superseded_by:
---

# ADR-microsoft-agent-framework-0001: Пробовать Microsoft Agent Framework

## Контекст

Для смешанного Python/.NET стека нужны общие agent abstractions, middleware и явные workflows.
AutoGen и Semantic Kernel имеют официального преемника, поэтому новый пилот следует делать
на Agent Framework, а не на прежних проектах.

## Рассмотренные варианты

1. **Microsoft Agent Framework** — multi-language, Harness, workflows и OTel; новый API.
2. **LangGraph / CrewAI** — зрелые Python-ориентированные альтернативы.
3. **Ничего не менять** — использовать разные собственные интеграции в каждом языке.

## Решение

Предлагается ограниченный Python/.NET пилот одного workflow с checkpoint и OTel.
AF Labs и необязательный Foundry hosting не включать в базовый сценарий.

## Критерии успеха

- `task_success_rate` — не ниже существующего agent baseline в обоих языковых сценариях.
- `human_interventions` — измерено для HITL и tool approvals.
- `agent_time_per_task` и `cost_per_task` — сопоставимы с baseline.
- Checkpoint recovery и сквозная трассировка воспроизводятся во всех тестовых прогонах.

## Последствия

- Плюсы: MIT, Python/.NET/Go, middleware, graph workflows и миграционные руководства.
- Минусы / риски: развивающийся API, различия пакетов, условия внешних сервисов.
- Что нужно сделать: зафиксировать версии и исключить experimental dependencies.

## Пересмотр

После пилота или при существенном изменении API и статуса преемственности AutoGen/SK.
