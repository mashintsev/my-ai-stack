---
title: Hindsight
slug: hindsight
category: frameworks
status: candidate
tags: [agent-memory, long-term-memory, hybrid-search, postgresql, mcp, self-hosted]
homepage: https://hindsight.ai/
license: MIT
version_tested:
added: 2026-12-04
review_by: 2027-03-04
summary: Слой долговременной памяти агентов на PostgreSQL с извлечением фактов, гибридным поиском и синтезом ответов.
---

# Hindsight

## Что это

Hindsight хранит память в PostgreSQL и предоставляет отдельные банки памяти. `retain` извлекает из входных данных факты и связи, `recall` объединяет семантический, полнотекстовый, графовый и временной поиск с повторным ранжированием, а `reflect` формирует ответ с опорой на сохранённые сведения. Наблюдения обобщают накопленные факты. Для интеграции доступны HTTP API, SDK и MCP.

Открытую версию под MIT можно развернуть самостоятельно. Hindsight Cloud и Enterprise поставляются отдельно. При самостоятельном размещении базы нужно отдельно выбрать модели и проверить, какие данные попадают в запросы к ним.

## Какую проблему решает

Помогает агенту продолжить работу после смены сессии, найти прежнее решение и учесть более позднее изменение. Раздельные операции поиска и синтеза позволяют проверить, какие сведения были найдены и где возникла ошибка.

## Как используем

Гипотеза пилота — дать агенту историю синтетического проекта с последовательными изменениями требований и измерить, насколько точно он извлекает актуальные решения и восстанавливает состояние на указанную дату. Собственных прогонов пока нет.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-hindsight.md) | Пробовать Hindsight | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Репозиторий и лицензия](https://github.com/hindsightai/hindsight).
- [Механизм поиска Recall](https://hindsight.ai/oss/developer/api/recall).
- [Варианты развёртывания](https://hindsight.ai/oss/cloud-enterprise/overview).
- [Конфигурация API](https://hindsight.ai/oss/developer/configuration).

Внешний контекст: [Thoughtworks Technology Radar, Vol. 35](../../../docs/sources/thoughtworks-technology-radar-vol-35.md) — Hindsight (Assess, № 113). Рекомендации автора не меняют наш статус или результаты.
