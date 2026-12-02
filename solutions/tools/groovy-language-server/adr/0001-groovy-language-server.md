---
id: ADR-groovy-language-server-0001
title: Пробовать Groovy Language Server
status: proposed
date: 2026-11-26
supersedes:
superseded_by:
---

# ADR-groovy-language-server-0001: Пробовать Groovy Language Server

## Контекст

Для Groovy в LSP-редакторах нет варианта с подтверждённым паритетом IntelliJ IDEA.
Groovy Language Server предоставляет основную семантику, но требует проверки classpath,
DSL и реальных editor integrations.

## Рассмотренные варианты

1. **Groovy Language Server** — специализированный Apache-2.0 LSP; ограниченный feature set.
2. **IntelliJ IDEA / Eclipse Groovy** — более глубокая IDE-интеграция без standalone LSP.
3. **Ничего не менять** — Java tooling и text search без Groovy analysis.

## Решение

Предлагается пилот на Groovy classes, Gradle scripts и Jenkinsfile с явным classpath.
Критичные отсутствующие возможности фиксировать, а не ожидать их от протокола.

## Критерии успеха

- `task_success_rate` — все поддерживаемые navigation, completion, references и rename tests пройдены.
- `human_interventions` — ручная настройка classpath и обход DSL ограничена согласованным уровнем.
- `agent_time_per_task` — время запуска и анализа измерено на проекте.
- Известные DSL-ложные срабатывания задокументированы; production build не зависит только от LSP.

## Последствия

- Плюсы: Apache-2.0, standalone LSP и настраиваемый JDK/classpath.
- Минусы / риски: DSL-семантика, ограниченные рефакторинги и отладка вне LSP.
- Что нужно сделать: подготовить feature matrix и отдельные build/test checks.

## Пересмотр

После пилота или при появлении более полного поддерживаемого Groovy LSP.
