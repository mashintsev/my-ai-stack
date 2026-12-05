---
title: Spring AI Agent
slug: spring-ai-agent
category: frameworks
status: candidate
tags: [java, kotlin, spring-ai, agent-orchestration, checkpointing, human-in-the-loop, a2a]
homepage: https://github.com/spring-projects-experimental/spring-ai-agent
license: Apache-2.0
version_tested:
added: 2026-12-04
review_by: 2027-03-04
summary: Экспериментальный фреймворк для Spring AI с типизированными графами, композицией агентов, возобновлением запусков и интеграцией A2A.
---

# Spring AI Agent

## Что это

Экспериментальные модули Spring для Java и Kotlin. Интерфейс `Agent<I, O>` задаёт типы входа и результата. `GraphAgent` исполняет граф с типизированными узлами и переходами, а `ModelGraphAgent` добавляет узлам доступ к модели. Есть Kotlin DSL, контекст исполнения и события запуска. Подключаемые модули хранят контрольные точки и историю сессии, а клиент и сервер A2A связывают локальных и удалённых агентов. Релиз v0.8.0 рассчитан на Spring AI 2.1, в родительском POM указан Spring Boot 4.2.0. Лицензия Apache-2.0. [Релиз v0.8.0](https://github.com/spring-projects-experimental/spring-ai-agent/releases/tag/v0.8.0), [модули и подключение](https://github.com/spring-projects-experimental/spring-ai-agent/blob/v0.8.0/README.md), [POM](https://github.com/spring-projects-experimental/spring-ai-agent/blob/v0.8.0/pom.xml).

## Какую проблему решает

Приложение может явно задать шаги сценария и переходы между ними, остановиться для получения ответа человека и продолжить тот же запуск. В исходниках v0.8.0 (`01cc5ea`) перехватчик `CheckpointFeature` сохраняет результат завершённого узла, сообщения и состояние контекста. При старте он загружает последнюю контрольную точку по идентификатору запуска, а `GraphWalker` продолжает обход с восстановленного состояния. По умолчанию хранилище находится в памяти. Для возобновления после перезапуска процесса нужно долговременное хранилище, например `FileCheckpointStore`. Параллельный узел возобновляется целиком, поэтому уже выполненные действия его ветвей могут повториться. [CheckpointFeature](https://github.com/spring-projects-experimental/spring-ai-agent/blob/v0.8.0/spring-ai-agent-checkpoint/src/main/java/org/springframework/ai/agent/checkpoint/CheckpointFeature.java#L78), [GraphWalker](https://github.com/spring-projects-experimental/spring-ai-agent/blob/v0.8.0/spring-ai-agent/src/main/java/org/springframework/ai/agent/graph/GraphWalker.java#L93), [ограничения параллельного исполнения](https://github.com/spring-projects-experimental/spring-ai-agent/blob/v0.8.0/DESIGN.md#parallel-execution).

[Spring AI Agent Utils](../spring-ai-agent-utils/) решает смежную задачу на уровне подключаемых навыков и инструментов Spring AI. Spring AI Agent представляет запуск и возобновление всего сценария через отдельные интерфейсы агента и графа.

## Как используем

Пока не используем. Гипотеза для пилота — обработка синтетического обращения по схеме «классификация → черновик → подтверждение → итог». После остановки на подтверждении перезапустить процесс и проверить, что тот же запуск продолжается с сохранённым черновиком. Использовать фиксированные ответы модели для проверки переходов и восстановления. Проверку стоимости выполнить отдельно на одинаковой модели для обеих конфигураций.

## Альтернативы

- **[LangGraph](../../orchestration/langgraph/)** предоставляет графы, контрольные точки и возобновление после ответа человека. Для Java-приложения потребует отдельного Python- или TypeScript-компонента. [Модель сохранения состояния](https://docs.langchain.com/oss/python/langgraph/persistence).
- **LangChain4j Agentic** предоставляет Java API для типизированных агентов и их композиции. Экспериментальный модуль потребует переноса интеграции с моделью и отдельной проверки семантики возобновления. [Документация LangChain4j](https://docs.langchain4j.dev/tutorials/agents/).
- **Spring AI ChatClient и прикладное состояние.** Последовательность шагов и запись черновика в БД остаются частью приложения. Этот подход подходит для одного линейного сценария с простой схемой переходов.

## Адаптация

Собственной адаптации пока нет.

## Примеры

В репозитории есть [интеграционный тест паузы и возобновления](https://github.com/spring-projects-experimental/spring-ai-agent/blob/v0.8.0/integration-tests/src/test/java/org/springframework/ai/agent/integration/HumanInTheLoopTests.java).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-spring-ai-agent.md) | Проверить возобновление типизированного сценария после перезапуска | proposed |

## Результаты

Изучены исходники v0.8.0. Сборку и исполнение не проверяли. См. [results.md](results.md).

## Ссылки

- [Репозиторий](https://github.com/spring-projects-experimental/spring-ai-agent).
- [Описание архитектуры](https://github.com/spring-projects-experimental/spring-ai-agent/blob/v0.8.0/DESIGN.md).
- [Лицензия](https://github.com/spring-projects-experimental/spring-ai-agent/blob/v0.8.0/LICENSE.txt).
