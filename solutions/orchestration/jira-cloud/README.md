---
title: Jira Cloud
slug: jira-cloud
category: orchestration
status: candidate
tags: [agent-orchestration, asdlc]
homepage: https://www.atlassian.com/software/jira/dev
license: Коммерческий облачный сервис
version_tested:
added: 2026-12-02
review_by: 2027-03-02
summary: Координирует работу людей и агентов через задачи Jira и историю сессий.
---

# Jira Cloud

## Что это

Координирует работу людей и агентов через задачи Jira и историю сессий.

## Какую проблему решает

Передать задачу агенту и восстановить по сессии, какое решение он принял — такой сценарий рассматриваем для пилота.

## Как используем

Гипотеза пилота. Передать задачу агенту и восстановить по сессии, какое решение он принял. Функции Plan и Scale на странице ведут в лист ожидания. Данных о собственном применении пока нет.

Во внутреннем процессе Atlassian задача связывает исходное требование, историю агентных сессий и проверку результата. Участие человека выбирается с учётом риска изменения.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-jira-cloud.md) | Пробовать Jira Cloud | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Описание поставщика](https://www.atlassian.com/software/jira/dev).
- [Разбор стека Jira](../../../docs/sources/atlassian-jira-dev.md).
- [Разбор программы State of AI SDLC](../../../docs/sources/atlassian-state-of-ai-sdlc.md).
