---
id: ADR-coderabbit-0001
title: Пробовать CodeRabbit
status: proposed
date: 2026-11-25
supersedes:
superseded_by:
---

# ADR-coderabbit-0001: Пробовать CodeRabbit

## Контекст

Рост agent-generated PR увеличивает нагрузку на review. Нужен независимый автоматический
проход, но ложные замечания и передача кода могут перекрыть выигрыш; self-hosted вариант
имеет существенный Enterprise-порог.

## Рассмотренные варианты

1. **CodeRabbit** — готовая PR platform; proprietary и тарифные ограничения.
2. **Qodo / Greptile** — другие коммерческие review-платформы.
3. **Ничего не менять** — обычное review и существующие CI checks.

## Решение

Предлагается shadow-пилот на размеченном историческом наборе PR без auto-merge.
До live-подключения согласовать тариф, data flow и права; не предполагать доступность self-host.

## Критерии успеха

- `review_findings_valid` — выше заранее согласованного порога на независимой разметке.
- `review_time` — снижается без роста `change_failure_rate`.
- `human_interventions` — учитывает отклонение ложных замечаний.
- Auto-merge отключён; все проверки доступов и data retention пройдены.

## Последствия

- Плюсы: второй review-контур, triage и интеграции с Git/IDE/CLI.
- Минусы / риски: false positives, доступ к коду, стоимость, self-host от 500 seats.
- Что нужно сделать: подготовить gold set PR и независимую разметку замечаний.

## Пересмотр

После shadow-пилота или при изменении тарифа, data flow и self-hosted требований.
