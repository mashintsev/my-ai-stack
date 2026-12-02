---
id: ADR-bmad-method-0001
title: Пробовать BMad Method
status: proposed
date: 2026-11-25
supersedes:
superseded_by:
---

# ADR-bmad-method-0001: Пробовать BMad Method

## Контекст

Для сложных изменений недостаточно spec-to-code: нужно сохранить продуктовые решения,
архитектуру и проверки в едином delivery flow. Полная методика может помочь, но добавляет
роли и процессные затраты, а v7 пока preview.

## Рассмотренные варианты

1. **BMad Method stable v6.12** — end-to-end процесс и роли; больше освоения.
2. **Spec Kit / OpenSpec** — более узкий spec/change workflow.
3. **Ничего не менять** — использовать существующие planning и coding practices.

## Решение

Предлагается пилот только stable v6.12 на одной средней feature с выбором planning path.
V7 preview и дополнительные modules не включать до отдельного решения.

## Критерии успеха

- `task_success_rate` — не ниже существующего delivery workflow.
- `rework_rate` и `defect_escape_rate` — измерены против baseline.
- `cycle_time` и `human_interventions` — показывают цену ролей и planning.
- Все обязательные решения и acceptance evidence прослеживаются в артефактах.

## Последствия

- Плюсы: целостный AiDD, адаптируемая глубина и открытые workflows.
- Минусы / риски: методическая сложность, process overhead, различия v6/v7.
- Что нужно сделать: зафиксировать stable-версию и минимально необходимые этапы.

## Пересмотр

После пилота; v7 оценивать отдельно после стабилизации и миграционного анализа.
