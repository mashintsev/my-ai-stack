---
id: ADR-deepagents-0001
title: Пробовать Deep Agents
status: proposed
date: 2026-11-25
supersedes:
superseded_by:
---

# ADR-deepagents-0001: Пробовать Deep Agents

## Контекст

Для длительных фоновых агентов нужны готовые persistence, subagents и context management.
Чистый LangGraph требует больше реализации, а интерактивный Claude Code покрывает другой
сценарий. Презентация подтверждает интерес к Deep Agents как альтернативному runtime.

## Рассмотренные варианты

1. **Deep Agents** — готовый MIT harness; opinionated defaults и зависимость от sandbox.
2. **LangGraph / Claude Agent SDK** — больше контроля либо готовый coding-tool loop.
3. **Ничего не менять** — сохранить текущие harness без отдельного background runtime.

## Решение

Предлагается ограниченный пилот persistent background agent с sandbox и recovery.
Статус живого соединения и транскрипт проверять отдельно от заявленной persistence состояния.

## Критерии успеха

- `task_success_rate` — не ниже существующего harness на выбранном наборе длинных задач.
- `human_interventions` — медиана не выше baseline после перезапусков.
- `cost_per_task` и `tokens_per_task` — включают subagents и context management.
- Все recovery-тесты продолжаются с ожидаемого состояния; негативные tool tests блокируются.

## Последствия

- Плюсы: MIT, готовый harness, LangGraph persistence и model flexibility.
- Минусы / риски: tool security, стоимость subagents, дополнительная observability-интеграция.
- Что нужно сделать: выбрать store, sandbox, live-status канал и failure matrix.

## Пересмотр

После пилота или при изменении LangGraph API и модели хранения состояния.
