---
title: Teamwork Graph CLI
slug: teamwork-graph-cli
category: tools
status: candidate
tags: [cli, context]
homepage: https://developer.atlassian.com/cloud/twg-cli/faq/
license: Не установлена для бинарного клиента
version_tested:
added: 2026-12-02
review_by: 2027-03-02
summary: Даёт агенту доступ из терминала к Teamwork Graph и облачным сервисам Atlassian.
---

# Teamwork Graph CLI

## Что это

Даёт агенту доступ из терминала к Teamwork Graph и облачным сервисам Atlassian.

## Какую проблему решает

Выполнить серию запросов к задачам через twg под выделенной ролью — такой сценарий рассматриваем для пилота.

## Как используем

Гипотеза пилота. Выполнить серию запросов к задачам через twg под выделенной ролью. CLI требует сети, а часть обогащённых запросов расходует Rovo credits. Данных о собственном применении пока нет.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-teamwork-graph-cli.md) | Пробовать Teamwork Graph CLI | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- [Описание поставщика](https://developer.atlassian.com/cloud/twg-cli/faq/).
- [Разбор стека Jira](../../../docs/sources/atlassian-jira-dev.md).
