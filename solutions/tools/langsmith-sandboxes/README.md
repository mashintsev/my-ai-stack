---
title: LangSmith Sandboxes
slug: langsmith-sandboxes
category: tools
status: candidate
tags: [sandbox, code-execution, filesystem, langsmith]
homepage: https://docs.langchain.com/langsmith/sandboxes
license: Commercial managed service
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Управляемые изолированные среды для команд, файлов и исполнения кода агентами.
---

# LangSmith Sandboxes

## Что это

Среда отделяет рабочие файлы и командное выполнение агента от приложения. Документация описывает программное создание среды и доступ к ней через CLI и SDK.

## Какую проблему решает

Даёт агенту отдельную рабочую среду для подготовки результатов и проверки изменений.

## Как используем

Гипотеза пилота. Прогнать тестовые задания в одноразовых средах. Проверить выполнение тестов, возврат артефакта, остановку команды и удаление состояния.

## Альтернативы

- [E2B](../../tools/e2b/README.md) — SDK и управляемые среды исполнения с командами и файлами.
- [Daytona](../../tools/daytona/README.md) — Рабочие sandbox-среды с API и SDK. Текущий production runtime закрыт.
- [Amazon Bedrock AgentCore](../../orchestration/bedrock-agentcore/README.md) — Code Interpreter или изолированные сессии, если нужен контур AWS.

Связи между компонентами и признаки распространённости альтернатив приведены
в [обзоре стека](../../../docs/langchain-stack.md).

## Адаптация и примеры

См. [заметки об адаптации](adapted/README.md) и [примеры](examples/README.md).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-langsmith-sandboxes.md) | Пробовать LangSmith Sandboxes | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация или репозиторий](https://docs.langchain.com/langsmith/sandboxes).
