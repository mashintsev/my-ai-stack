---
id: ADR-kotlin-lsp-0001
title: Пробовать Kotlin Language Server
status: proposed
date: 2026-11-26
supersedes:
superseded_by:
---

# ADR-kotlin-lsp-0001: Пробовать Kotlin Language Server

## Контекст

Для чистого Kotlin нужен официальный LSP с IntelliJ-семантикой без обязательной Ultimate
подписки. Kotlin LSP соответствует этому требованию, но остаётся Alpha и содержит proprietary
компоненты.

## Рассмотренные варианты

1. **Kotlin LSP** — официальный JetBrains LSP; Alpha и AGP experimental.
2. **IntelliJ extension / fwcd server** — смешанные проекты и DAP либо community open source.
3. **Ничего не менять** — desktop IDEA или basic text tooling.

## Решение

Предлагается standalone CLI пилот на Gradle/KMP проекте с зафиксированной версией.
Для смешанного Java/Kotlin и Bazel отдельно сравнить с IntelliJ extension.

## Критерии успеха

- `task_success_rate` — все completion, diagnostics, references, rename и formatting tests пройдены.
- `human_interventions` — ручные classpath/indexing исправления не превышают baseline.
- `agent_time_per_task` — import и LSP response time измерены на проекте.
- Все тесты воспроизводятся на закреплённой версии; proprietary/data-sharing условия приняты явно.

## Последствия

- Плюсы: официальный IntelliJ-powered Kotlin, standalone CLI и отсутствие Ultimate fee.
- Минусы / риски: Alpha, частичная закрытость, AGP maturity и editor-specific различия.
- Что нужно сделать: закрепить release и подготовить Gradle/KMP feature matrix.

## Пересмотр

После пилота, при смене статуса Alpha или выборе смешанного Java/Kotlin контура.
