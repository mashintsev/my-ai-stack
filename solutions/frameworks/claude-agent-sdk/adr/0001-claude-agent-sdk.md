---
id: ADR-claude-agent-sdk-0001
title: Пробовать Claude Agent SDK
status: proposed
date: 2026-11-25
supersedes:
superseded_by:
---

# ADR-claude-agent-sdk-0001: Пробовать Claude Agent SDK

## Контекст

Для внутренних automation-сценариев недостаточно интерактивного Claude Code: нужны
программные permissions, hooks, custom tools и восстановление сессий. Самостоятельная
реализация этих механизмов увеличивает стоимость и риск ошибок.

## Рассмотренные варианты

1. **Claude Agent SDK** — готовый harness Claude Code; commercial terms и зависимость от CLI.
2. **LangGraph / Microsoft Agent Framework** — provider-neutral frameworks, но больше
   собственной реализации coding-инструментов.
3. **Ничего не менять** — оставить интерактивный CLI и не встраивать агента в backend.

## Решение

Предлагается небольшой пилот internal agent с ограниченным набором инструментов,
детерминированным hook и session resume. До пилота проверить условия сервиса и данные.

## Критерии успеха

- `task_success_rate` — не ниже эквивалентного интерактивного сценария.
- `human_interventions` — измерено для каждого класса разрешений.
- `cost_per_task` и `tokens_per_task` — зафиксированы вместе с версиями SDK/CLI.
- Hook блокирует все запрещённые тестовые команды, а сессия возобновляется после рестарта.

## Последствия

- Плюсы: готовый tool loop, hooks, MCP и sessions.
- Минусы / риски: vendor lock-in, commercial terms, allowlist не заменяет sandbox.
- Что нужно сделать: подготовить негативные тесты разрешений и зафиксировать версии.

## Пересмотр

После пилота, при изменении условий сервиса либо несовместимом обновлении SDK/CLI.
