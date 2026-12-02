---
title: mini-SWE-agent
slug: mini-swe-agent
category: agents
status: candidate
tags: [coding-agent, cli, open-source, sandbox, evals, local-llm]
homepage: https://mini-swe-agent.com/
license: MIT
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Минимальный Python-агент для задач в репозитории и воспроизводимых испытаний моделей.
---

# mini-SWE-agent

## Что это

mini-SWE-agent выполняет shell-команды, передаёт их вывод модели и сохраняет
историю прогона. У проекта есть интерактивная CLI, пакетный режим и Python API.
Поддерживаются локальное выполнение, Docker и другие среды, а также локальные
и облачные модели. [Репозиторий](https://github.com/SWE-agent/mini-swe-agent), [документация CLI](https://mini-swe-agent.com/latest/usage/mini/).

## Какую проблему решает

Подходит как базовый агент для сравнения моделей на одинаковых задачах.
Небольшой цикл исполнения и сохранённая траектория упрощают разбор причин,
по которым агент изменил файл или остановился.

## Как используем

Гипотеза пилота — прогнать задания на исправление функциональных дефектов в
одноразовых контейнерах. Сравнить с [Aider](../aider/) на одной модели, закрепив
исходный коммит и тесты. Траектории хранить как артефакты с ограниченным доступом.

## Адаптация

См. [заметки об адаптации](adapted/README.md).

## Примеры

См. [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-mini-swe-agent.md) | Пробовать mini-SWE-agent | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений пока нет.

## Ссылки

- [Код и лицензия MIT](https://github.com/SWE-agent/mini-swe-agent).
- [Среды исполнения](https://mini-swe-agent.com/latest/advanced/environments/).
- [CLI и режимы подтверждения](https://mini-swe-agent.com/latest/usage/mini/).
