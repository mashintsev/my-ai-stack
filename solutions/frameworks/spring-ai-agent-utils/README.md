---
title: Spring AI Agent Utils
slug: spring-ai-agent-utils
category: frameworks
status: candidate
tags: [java, spring-ai, agent-skills, tool-calling, subagents, observability]
homepage: https://spring-ai-community.github.io/spring-ai-agent-utils/
license: Apache-2.0
version_tested:
added: 2026-12-04
review_by: 2027-03-04
summary: Библиотека для Spring AI с загрузкой навыков из Markdown, подключаемыми инструментами, делегированием подагентам и наблюдением за вызовами.
---

# Spring AI Agent Utils

## Что это

Библиотека сообщества Spring AI для встраивания агентных возможностей в Java-приложения. В основном модуле есть загрузка навыков, файловые инструменты, вопросы пользователю, файловая память, делегирование и наблюдение за вызовами инструментов. Взаимодействие с удалёнными подагентами по A2A вынесено в отдельный модуль. Лицензия Apache-2.0. [Обзор модулей версии v0.14.0](https://github.com/spring-ai-community/spring-ai-agent-utils/blob/v0.14.0/README.md).

Релиз v0.14.0 перешёл на Spring AI 2.1 и Spring Boot 4.2. В требованиях самого модуля указан Java 17+, а совместимость JDK для всего приложения нужно проверять по его зависимостям. Релиз изучен статически по тегу v0.14.0, коммит `1e9fc07`. [Релиз v0.14.0](https://github.com/spring-ai-community/spring-ai-agent-utils/releases/tag/v0.14.0), [требования модуля](https://github.com/spring-ai-community/spring-ai-agent-utils/blob/v0.14.0/README.md#requirements).

## Какую проблему решает

В приложении на Spring AI можно хранить сценарные инструкции в `SKILL.md` и давать модели доступ к ним по мере необходимости. `SkillsTool.Builder.build()` убирает дубли по имени и добавляет перечень навыков в описание `ToolCallback` с именем `Skill`. По этому перечню модель выбирает навык, а вызов инструмента возвращает текст выбранной инструкции для продолжения диалога. Список инструментов приложения и права доступа задаются отдельно. [Документация SkillsTool](https://github.com/spring-ai-community/spring-ai-agent-utils/blob/v0.14.0/docs/tools/SkillsTool.md), [реализация SkillsTool](https://github.com/spring-ai-community/spring-ai-agent-utils/blob/1e9fc07e3dfbe7b1f0653c023a5efdee89fa658d/spring-ai-agent-utils/src/main/java/org/springaicommunity/agent/tools/SkillsTool.java#L72).

## Как используем

Пока не используем. Гипотеза для пилота — классификация синтетических обращений в службу поддержки. Подключить два навыка с разными правилами классификации и один типизированный инструмент чтения справочника. Сравнить с текущим подходом, где обе инструкции передаются в системном промпте. Пилот охватывает выбор навыка, корректность структурированного ответа и стоимость вызовов модели.

## Альтернативы

- **Spring AI без расширения.** Реализовать узкий загрузчик навыков на стандартном `ToolCallback`. Сохраняет существующую архитектуру, но загрузку, валидацию и сопровождение берёт на себя команда. [Spring AI Tool Calling](https://docs.spring.io/spring-ai/reference/api/tools.html).
- **LangChain4j.** Java-альтернатива для новых сервисов. Экспериментальный модуль `langchain4j-skills` загружает `SKILL.md` из файловой системы или classpath и активирует навыки по запросу через AI Services. В существующем сервисе на Spring AI потребуется перенести интеграцию с моделью. [LangChain4j Skills](https://docs.langchain4j.dev/tutorials/skills/).
- **Сохранить текущий подход.** Включать инструкции в системный промпт. Подходит для небольшого набора стабильных правил, но каждая заявка получает весь набор инструкций.

## Адаптация

Собственной адаптации пока нет.

## Примеры

Для ознакомления доступен [официальный пример загрузки навыков](https://github.com/spring-ai-community/spring-ai-agent-utils/tree/v0.14.0/examples/skills-demo).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-spring-ai-agent-utils.md) | Проверить выбор навыков по запросу в приложении на Spring AI | proposed |

## Результаты

Собственных измерений нет. См. [results.md](results.md).

## Ссылки

- [Репозиторий и исходный код](https://github.com/spring-ai-community/spring-ai-agent-utils).
- [Лицензия Apache-2.0](https://github.com/spring-ai-community/spring-ai-agent-utils/blob/v0.14.0/LICENSE).
