---
id: ADR-langgraph-0001
title: Пробовать LangGraph
status: proposed
date: 2026-11-25
supersedes:
superseded_by:
---

# ADR-langgraph-0001: Пробовать LangGraph

## Контекст

Для длительных agent workflows нужны явное состояние, паузы и восстановление, которых нет
в простом prompt loop. При этом control plane OpenClaw и протокол A2A решают другие задачи.

## Рассмотренные варианты

1. **LangGraph** — agent-native state graph и checkpoints; низкоуровневый API.
2. **Temporal / CrewAI** — общий durable execution либо более высокоуровневые агенты.
3. **Ничего не менять** — оставить линейный harness и ручное восстановление.

## Решение

Предлагается пилот одного state graph с LLM и детерминированными узлами, checkpoint и
ручным approve. Multi-agent расширение рассматривать только после baseline.

## Критерии успеха

- `task_success_rate` — не ниже линейного harness baseline.
- `human_interventions` — измерено для пауз и повторных запусков.
- `agent_time_per_task` и `cost_per_task` — не деградируют сверх согласованного порога.
- После принудительного сбоя все тестовые workflows продолжаются с ожидаемого состояния.

## Последствия

- Плюсы: явный контроль состояния, HITL, MIT и независимость от LangChain.
- Минусы / риски: сложность graph design, persistence и отдельная production platform.
- Что нужно сделать: выбрать checkpointer, recovery cases и ограниченный workflow.

## Пересмотр

После recovery-пилота или при изменении модели LangGraph/LangSmith deployment.
