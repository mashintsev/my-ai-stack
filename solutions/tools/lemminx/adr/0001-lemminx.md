---
id: ADR-lemminx-0001
title: Пробовать Eclipse LemMinX
status: proposed
date: 2026-11-26
supersedes:
superseded_by:
---

# ADR-lemminx-0001: Пробовать Eclipse LemMinX

## Контекст

Для XML/XSD нужны validation, completion и навигация вне полной IDE. LemMinX предоставляет
их через LSP, но корректность зависит от schema resolution, namespaces и extensions.

## Рассмотренные варианты

1. **Eclipse LemMinX** — XSD-aware LSP; runtime и schema configuration.
2. **IntelliJ XML / xmllint** — IDE analysis либо детерминированная CLI validation.
3. **Ничего не менять** — plain text и отдельные build checks.

## Решение

Предлагается пилот на XML с XSD, namespaces и offline schema fixtures. Сравнить результаты
с `xmllint`, чтобы отделить ошибки LSP от реальных нарушений schema.

## Критерии успеха

- `task_success_rate` — все valid/invalid XSD, completion, hover и formatting tests пройдены.
- `human_interventions` — ручная настройка schema locations ограничена документированной конфигурацией.
- `agent_time_per_task` — startup и validation time измерены на проектном наборе.
- Результаты валидатора совпадают с независимым `xmllint` baseline на fixture set.

## Последствия

- Плюсы: EPL-2.0, XSD-aware editing, extensions и несколько clients.
- Минусы / риски: runtime, schema resolution и extension-specific различия.
- Что нужно сделать: подготовить offline schemas и независимый validation baseline.

## Пересмотр

После пилота или при необходимости специализированных schema extensions.
