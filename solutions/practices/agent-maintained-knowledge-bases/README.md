---
title: Agent-maintained knowledge bases
slug: agent-maintained-knowledge-bases
category: practices
status: candidate
tags: [technology-radar, agent-engineering]
homepage: https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf
license: "Практика, отдельная лицензия не указана"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Поддержка базы знаний агентом с неизменными первоисточниками и контролем человека.
---

# Agent-maintained knowledge bases

## Что это

Поддержка базы знаний агентом с неизменными первоисточниками и контролем человека. Сформулировано по описанию практики в Radar.

## Какую проблему решает

Задача: сверка актуальности синтетической вики. Без специализированного подхода остаётся вариант: ручное ведение документации.

## Как используем

Гипотеза пилота: сверка актуальности синтетической вики. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-agent-maintained-knowledge-bases.md) | Пробовать Agent-maintained knowledge bases | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Agent-maintained knowledge bases — первоисточник](https://www.thoughtworks.com/content/dam/thoughtworks/documents/radar/2026/11/tr_technology_radar_vol_35_en.pdf).
- [Thoughtworks Technology Radar, Vol. 35, позиция 8 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).

### Непрерывное документирование

Гайд предлагает пополнять знания по выявленной нехватке сведений и готовить черновики из разрешённых рабочих материалов. Публикация производится только после проверки владельцем; исходные записи и их происхождение сохраняются. См. [DDC](../demand-driven-context/README.md).

Источник: [Pragmatic KM Guide](../../../docs/sources/pragmatic-km-guide.md).
