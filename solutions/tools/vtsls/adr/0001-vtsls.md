---
id: ADR-vtsls-0001
title: Пробовать vtsls
status: proposed
date: 2026-11-26
supersedes:
superseded_by:
---

# ADR-vtsls-0001: Пробовать vtsls

## Контекст

Для JavaScript, TypeScript и React нужен один функциональный LSP с VS Code-семантикой.
vtsls предоставляет широкий набор возможностей, но является best-effort wrapper и зависит
от client-specific handling и tsserver resources.

## Рассмотренные варианты

1. **vtsls** — почти VS Code-native features; wrapper и client-specific ограничения.
2. **typescript-language-server / WebStorm** — более простой LSP либо полная JetBrains IDE.
3. **Ничего не менять** — basic syntax и text search.

## Решение

Предлагается пилот `vtsls --stdio` на React TypeScript monorepo с workspace SDK.
Сравнить с `typescript-language-server`, включая память и сложные refactorings.

## Критерии успеха

- `task_success_rate` — все diagnostics, auto-import, rename и required refactor tests пройдены.
- `human_interventions` — client-specific commands и workspace SDK настраиваются без постоянных исправлений.
- `agent_time_per_task` — completion и project load измерены на одном monorepo.
- Память tsserver остаётся в согласованном лимите; известные client limitations задокументированы.

## Последствия

- Плюсы: MIT, единый JS/TS/JSX/TSX server и богатые code actions.
- Минусы / риски: wrapper robustness, память и неполная editor-agnostic функциональность.
- Что нужно сделать: определить client capabilities и fallback на tsserver tests/build.

## Пересмотр

После пилота или при несовместимости клиента с необходимыми refactorings.
