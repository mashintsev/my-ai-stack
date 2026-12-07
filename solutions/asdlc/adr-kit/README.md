---
title: adr-kit
slug: adr-kit
category: asdlc
status: candidate
tags: [adr, agent-skills, architecture, ci]
homepage: https://github.com/rvdbreemen/adr-kit
license: "MIT"
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Инструментарий авторинга, поиска и контроля соблюдения ADR для coding agents.
---

# adr-kit

## Что это

README описывает поиск релевантных ADR, загрузку контекста, локальные проверки и CI, навыки авторинга, связи замещения и MCP-интерфейс. Заявленные возможности не заменяют проверку конкретного правила.

## Какую проблему решает

Помогает применить действующий ADR при реализации задачи и отследить проверяемое несоответствие изменения.

## Как используем

Гипотеза пилота. На синтетическом наборе ADR и обычных изменений проверить retrieval и замечания по заранее размеченным архитектурным ограничениям. Собственных результатов нет.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-adr-kit.md) | Пробовать adr-kit | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Первоисточник](https://github.com/rvdbreemen/adr-kit).
- [Разбор Pragmatic KM Guide](../../../docs/sources/pragmatic-km-guide.md).
