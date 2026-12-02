---
title: OpenHands
slug: openhands
category: agents
status: candidate
tags: [coding-agent, self-hosted, sandbox, local-llm, agent-sdk, acp, open-source, aipdlc]
homepage: https://www.openhands.dev/
license: MIT (Agent Canvas and SDK)
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Платформа coding-агентов с открытыми Agent Canvas и SDK, локальными моделями и Docker-исполнением.
---

# OpenHands

## Что это

OpenHands объединяет интерфейс **Agent Canvas** и **Software Agent SDK**.
Canvas позволяет запускать агентов в интерактивных сессиях и настраивать
автоматизации. SDK включает **Agent Server**, который выполняет агентный цикл
и обслуживает сессии. Canvas подключается к локальному или удалённому серверу.
Отдельные предложения **Cloud** и **Enterprise** добавляют управляемую
инфраструктуру или корпоративное администрирование соответственно.
[Обзор продуктов](https://docs.openhands.dev/overview/introduction).

Canvas и SDK распространяются по MIT. В Canvas можно подключить локальный
модельный сервер, например Ollama или vLLM, и запускать каждую сессию в
отдельном Docker-контейнере. Для этого режима проект и данные сессии
монтируются явно. Настройки выдаваемого агенту доступа к файлам и сети
зависят от развёртывания.
[Локальные модели](https://docs.openhands.dev/openhands/usage/llms/local-llms),
[Docker-исполнение сессий](https://docs.openhands.dev/openhands/usage/agent-canvas/backend-setup/docker-execution).

## Какую проблему решает

Позволяет передавать многошаговые правки агенту в собственном контуре и
получать diff для ревью. Интерфейс, рабочую среду и модельный сервер можно
выбирать отдельно. При внешней модели часть кода и вывода инструментов
может попасть в модельный запрос.

## Рекомендация whitepaper

Раздел 8.7, с. 145, предлагает OpenHands self-hosted с локальной моделью, а с. 146
приоритизирует Aider и OpenHands как переходный open-source вариант. Документ сам
отмечает разрыв многошаговой автономии с ведущими проприетарными CLI.

## Как используем

Гипотеза пилота — Agent Canvas с Docker-контейнером на сессию и локальной
моделью. Использовать синтетический репозиторий, выделенную копию рабочего
каталога и сетевой доступ только к модельному серверу. Сравнить качество
изменений и ручные вмешательства с Aider на той же модели и тех же задачах.

## Дополнения текущего стека

[goose](../goose/) предлагает локальный ACP runtime. [OpenCode](../opencode/)
и [Codex CLI](../codex-cli/) можно запускать из Canvas через ACP. Если нужен
программно встраиваемый агент, Software Agent SDK сопоставим по назначению с
[Deep Agents](../../frameworks/deepagents/). Стоит сравнить контракты
исполнения инструментов, сессий и хранения состояния.
[ACP в Agent Canvas](https://docs.openhands.dev/openhands/usage/agent-canvas/acp-agents).

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение |
|---|---|---|---|
| **OpenHands** | Agent Canvas и SDK под MIT | Рабочие сессии, выбор модели и Docker-исполнение | Собственная эксплуатация сервера и sandbox |
| [Aider](../aider/) | Локальная CLI, Apache-2.0 | Короткий Git-цикл для точечных правок | Подготовку изолированной среды берёт на себя команда |
| [mini-SWE-agent](../mini-swe-agent/) | Локальная CLI и пакетный режим, MIT | Минимальный агент и траектории для сравнительных прогонов | Командный интерфейс и самостоятельный сбор результатов |
| [Replicas](../replicas/) | Управляемая платформа | Фоновые сессии в отдельных VM с выбором агента | Среда и хранение зависят от условий сервиса |
| [Devin](../devin/) | Коммерческий облачный агент | Готовый маршрут от задачи до проверок и PR | Собственный API и рабочая среда |

## Публичные референсы

- [Архитектура Agent Canvas](https://docs.openhands.dev/openhands/usage/agent-canvas/architecture).
- [Репозиторий OpenHands](https://github.com/OpenHands/OpenHands).
- [Software Agent SDK](https://github.com/OpenHands/software-agent-sdk).
- [Релизы OpenHands](https://github.com/OpenHands/OpenHands/releases).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; публичные руководства указаны выше.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-openhands.md) | Пробовать OpenHands | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [AI-Disrupt PDLC whitepaper, раздел 8.7, с. 145–146](https://aipdlc.ru/documents/ru/whitepaper_full_ru.pdf).
- [Лицензия OpenHands](https://github.com/OpenHands/OpenHands/blob/main/LICENSE).
- [Лицензия Software Agent SDK](https://github.com/OpenHands/software-agent-sdk/blob/main/LICENSE).
