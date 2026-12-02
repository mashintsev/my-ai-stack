---
id: ADR-spec-kit-0001
title: Пробовать Spec Kit
status: proposed
date: 2026-11-25
supersedes:
superseded_by:
---

# ADR-spec-kit-0001: Пробовать Spec Kit

## Контекст

При работе coding-агента требования и приёмка часто остаются в чате, а объём изменений не
доказывает их правильность. Нужен повторяемый spec-driven процесс с проверками и историей.

## Рассмотренные варианты

1. **Spec Kit** — полный SDD и дополнительные процессы; больше ceremony.
2. **OpenSpec / BMad Method** — более лёгкий либо более широкий delivery-процесс.
3. **Ничего не менять** — использовать обычные prompts и review без единых артефактов.

## Решение

Предлагается пилот одной feature и одного bug fix на Spec Kit с ручным review артефактов.
Сторонние extensions не включать до отдельного security review.

## Критерии успеха

- `task_success_rate` — не ниже обычного prompt workflow.
- `rework_rate` — ниже baseline на сопоставимых задачах.
- `cycle_time` и `human_interventions` — измерить цену артефактов и проверок.
- Все acceptance scenarios подтверждены тестами; convergence не принимается без evidence.

## Последствия

- Плюсы: версионируемые требования, gates, воспроизводимый процесс и agent integrations.
- Минусы / риски: дополнительные артефакты, ложная полнота specs, community supply chain.
- Что нужно сделать: выбрать задачи, baseline и минимальный набор обязательных gates.

## Пересмотр

После пилота; упростить процесс, если цена артефактов превышает снижение rework.
