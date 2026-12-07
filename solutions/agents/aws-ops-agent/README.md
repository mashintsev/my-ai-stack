---
title: AWS Ops Agent (AWS DevOps Agent)
slug: aws-ops-agent
category: agents
status: candidate
tags: [technology-radar, ai-stack]
homepage: https://aws.amazon.com/ops-agent/
license: "Коммерческая служба AWS"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Управляемый сервис анализа эксплуатационных инцидентов.
---

# AWS Ops Agent (AWS DevOps Agent)

## Что это

Управляемый сервис анализа эксплуатационных инцидентов. Назначение сверено с официальным источником; условия всех коммерческих редакций и использования SDK требуют отдельной проверки.

## Какую проблему решает

Задача: проверка диагностических рекомендаций на синтетических инцидентах. Без специализированного подхода остаётся вариант: ручная диагностика по телеметрии.

## Как используем

Гипотеза пилота: проверка диагностических рекомендаций на синтетических инцидентах. Проверять на обезличенных или синтетических материалах; собственных результатов нет. Не использовать в производственной среде до проверки применимости и полномочий.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-aws-ops-agent.md) | Пробовать AWS Ops Agent (AWS DevOps Agent) | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [AWS Ops Agent (AWS DevOps Agent) — первоисточник](https://aws.amazon.com/ops-agent/).
- [Thoughtworks Technology Radar, Vol. 35, позиция 60 — разбор](../../../docs/sources/thoughtworks-technology-radar-vol-35.md).
