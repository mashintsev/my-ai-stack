---
title: Atlassian Teamwork Graph
slug: teamwork-graph
category: tools
status: candidate
tags: [knowledge-graph, context]
homepage: https://developer.atlassian.com/platform/teamwork-graph/twg-cli/
license: Коммерческий облачный сервис
version_tested:
added: 2026-12-02
review_by: 2027-03-02
summary: Связывает задачи, документы, людей и действия из подключённых источников с учётом прав доступа.
---

# Atlassian Teamwork Graph

## Что это

Связывает задачи, документы, людей и действия из подключённых источников с учётом прав доступа.

## Какую проблему решает

Найти связанную с задачей спецификацию и проверить выдачу под двумя ролями — такой сценарий рассматриваем для пилота.

## Как используем

Гипотеза пилота. Найти связанную с задачей спецификацию и проверить выдачу под двумя ролями. Данных о собственном применении пока нет.

В опубликованном кейсе Atlassian связи между источниками помогают определить владельца сервиса, его зависимости и недавние изменения. Это отдельный сценарий проверки полноты контекста в пилоте.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-teamwork-graph.md) | Пробовать Atlassian Teamwork Graph | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Описание поставщика](https://developer.atlassian.com/platform/teamwork-graph/twg-cli/).
- [Разбор стека Jira](../../../docs/sources/atlassian-jira-dev.md).
- [Разбор программы State of AI SDLC](../../../docs/sources/atlassian-state-of-ai-sdlc.md).
