---
id: ADR-intellij-java-kotlin-lsp-0001
title: Пробовать Java and Kotlin by IntelliJ IDEA
status: proposed
date: 2026-11-26
supersedes:
superseded_by:
---

# ADR-intellij-java-kotlin-lsp-0001: Пробовать Java and Kotlin by IntelliJ IDEA

## Контекст

Для Java и смешанных Kotlin-проектов нужен наиболее близкий к IntelliJ LSP. Eclipse JDT LS
бесплатен и зрел, но не воспроизводит JetBrains analysis/refactorings. Официальный IntelliJ
вариант требует оценки подписки, indexing и совместимости редактора.

## Рассмотренные варианты

1. **Java & Kotlin by IntelliJ IDEA** — ближайшая IntelliJ-семантика и DAP; Ultimate после trial.
2. **Eclipse JDT LS** — бесплатный Java LSP с другой project/analysis моделью.
3. **Ничего не менять** — text search и существующие IDE без общего LSP.

## Решение

Предлагается сравнительный пилот с JDT LS на Maven/Gradle проекте, включая DAP и время
индексации. Решение о подписке принимается только после измерения разницы.

## Критерии успеха

- `task_success_rate` — все import, navigation, diagnostics, rename и debug acceptance-тесты пройдены.
- `human_interventions` — ручные исправления import/indexing не превышают JDT LS baseline.
- `agent_time_per_task` — время indexing и LSP-запросов измерено на одном проекте.
- `cost_per_task` — учитывает Ultimate subscription и ресурсы indexing.

## Последствия

- Плюсы: IntelliJ-семантика, mixed Java/Kotlin, Bazel и DAP.
- Минусы / риски: подписка, indexing, VS Code surfaces и неполный parity с desktop IDE.
- Что нужно сделать: подготовить feature matrix и отключить конфликтующие Java extensions.

## Пересмотр

После сравнительного пилота и до окончания trial или покупки подписки.
