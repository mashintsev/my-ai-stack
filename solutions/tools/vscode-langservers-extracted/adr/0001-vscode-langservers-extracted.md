---
id: ADR-vscode-langservers-extracted-0001
title: Пробовать VS Code Language Servers
status: proposed
date: 2026-11-26
supersedes:
superseded_by:
---

# ADR-vscode-langservers-extracted-0001: Пробовать VS Code Language Servers

## Контекст

Для HTML и CSS нужна зрелая VS Code-семантика вне полной IDE. Extracted servers предоставляют
её под MIT, но не воспроизводят все JetBrains/framework-specific inspections.

## Рассмотренные варианты

1. **VS Code Language Servers** — готовые standalone HTML/CSS LSP; framework limits.
2. **WebStorm / built-in VS Code** — полная IDE либо встроенная реализация без standalone server.
3. **Ничего не менять** — syntax highlighting и ручная проверка.

## Решение

Предлагается пилот HTML и CSS servers на проектных templates и stylesheets с vtsls для JSX.
Framework-specific требования выносить в отдельные extensions, а не ожидать их от базового LSP.

## Критерии успеха

- `task_success_rate` — все validation, completion, navigation и formatting tests пройдены.
- `human_interventions` — ручная настройка документов и associations зафиксирована.
- `agent_time_per_task` — startup и response time измерены на проектном наборе файлов.
- Известные framework-specific ложные срабатывания документируются; build validators остаются.

## Последствия

- Плюсы: MIT, знакомая VS Code-семантика и standalone commands.
- Минусы / риски: отсутствие полной JetBrains/framework логики и отдельные дополнения.
- Что нужно сделать: подготовить HTML/CSS fixture и список необходимых extensions.

## Пересмотр

После пилота или при необходимости специализированных framework language servers.
