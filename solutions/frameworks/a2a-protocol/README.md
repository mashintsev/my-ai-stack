---
title: Agent2Agent Protocol
slug: a2a-protocol
category: frameworks
status: candidate
tags: [a2a, protocol, multi-agent, interoperability, orchestration, aipdlc]
homepage: https://a2a-protocol.org/
license: Apache-2.0
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Открытый протокол обнаружения, сообщений и делегирования задач между независимыми агентами.
---

# Agent2Agent Protocol

## Что это

Открытый протокол A2A для interoperable взаимодействия непрозрачных агентных
приложений: обнаружение возможностей, сообщения, задачи и делегирование без
раскрытия внутренней памяти и реализации. Официальные SDK доступны для нескольких
языков. A2A дополняет MCP, а не заменяет его.

## Какую проблему решает

Интеграции агентов разных платформ иначе требуют bespoke API и раскрытия внутреннего
состояния. A2A стандартизирует границу делегирования и координации.

## Рекомендация whitepaper

Раздел 4.1, с. 72–73, включает брокер и координатор A2A в слой ИИ. В разделе 4.2,
с. 75 и 82, A2A рекомендуется для координации фаз и команд. При этом с. 7 документ
предостерегает от сложной мультиагентной оркестрации до устойчивого результата
одного агента — это ограничение обязательно для внедрения.

## Как используем

Пока не используем. Пилот возможен только после базового single-agent результата:
два агента с передачей задачи, спецификации и evidence bundle, с измерением цены
координации.

## Связь с orchestration frameworks

A2A стандартизирует границу независимых агентов, а
[LangGraph](../../orchestration/langgraph/), [CrewAI](../../orchestration/crewai/) и
[Microsoft Agent Framework](../../orchestration/microsoft-agent-framework/) управляют
внутренним execution. CrewAI и Microsoft Agent Framework документируют A2A-интеграции;
выбор framework не устраняет ограничение сначала доказать single-agent результат.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение |
|---|---|---|---|
| **A2A** | Открытый protocol + SDK; Apache-2.0 | Межплатформенное делегирование opaque agents | Не устраняет стоимость и сложность multi-agent систем |
| ACP | Открытый agent communication protocol | Обмен сообщениями между агентами | Меньше экосистема и совместимость зависят от реализаций |
| LangGraph | Framework; open-source | Явный граф состояний и оркестрация в одном приложении | Не стандарт взаимодействия независимых систем |
| MCP | Открытый protocol; Apache-2.0/MIT | Доступ агента к инструментам и данным | Другой слой: не предназначен для полноценного agent-agent delegation |

## Публичные референсы

- [Официальное введение, SDK и примеры](https://a2a-protocol.org/latest/).
- [Спецификация](https://a2a-protocol.org/latest/specification/).
- [Примеры интеграций](https://github.com/a2aproject/a2a-samples).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; публичные samples указаны выше.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-a2a-protocol.md) | Пробовать Agent2Agent Protocol | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [AI-Disrupt PDLC whitepaper, с. 7 и разделы 4.1–4.2, с. 72–75 и 82](https://aipdlc.ru/documents/ru/whitepaper_full_ru.pdf).
- [Репозиторий спецификации и лицензия](https://github.com/a2aproject/A2A).
