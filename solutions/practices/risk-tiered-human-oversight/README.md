---
title: Risk-tiered human oversight
slug: risk-tiered-human-oversight
category: practices
status: candidate
tags: [technology-radar, agent-engineering]
homepage: https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf
license: "Практика, отдельная лицензия не указана"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Соразмерная риску глубина человеческой проверки изменений.
---

# Risk-tiered human oversight

## Что это

Соразмерная риску глубина человеческой проверки изменений. Сформулировано по описанию практики в Radar.

## Какую проблему решает

Задача: классификация изменений с обязательной проверкой чувствительных решений. Без специализированного подхода остаётся вариант: одинаковое ревью всех изменений.

## Как используем

Гипотеза пилота: классификация изменений с обязательной проверкой чувствительных решений. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-risk-tiered-human-oversight.md) | Пробовать Risk-tiered human oversight | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Risk-tiered human oversight — первоисточник](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf).
- [Thoughtworks Technology Radar, Vol. 35, позиция 17 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).

Внешний контекст: [Thoughtworks Technology Radar, Vol. 35](../../../docs/sources/thoughtworks-technology-radar-vol-35.md) — Human-in-the-loop theater (Caution, № 42). Рекомендации автора не меняют наш статус или результаты.

### Приёмка знаний

Для публикации автоматически подготовленной документации проверка должна подтверждать факты, применимость и источник; простое подтверждение черновика не заменяет экспертное ревью.

Источник: [Pragmatic KM Guide](../../../docs/sources/pragmatic-km-guide.md).
