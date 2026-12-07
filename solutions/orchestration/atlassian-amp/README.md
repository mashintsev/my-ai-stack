---
title: Atlassian Agentic Multiplayer Protocol (AMP)
slug: atlassian-amp
category: orchestration
status: candidate
tags: [atlassian, collaboration, agent-identity, governance, context]
homepage: https://www.atlassian.com/platform/agentic-multiplayer-protocol
license: Платформенная концепция Atlassian, отдельная открытая лицензия не установлена
version_tested:
added: 2026-12-07
review_by: 2027-03-07
summary: Платформенный подход Atlassian к совместному рабочему контексту, идентификации и атрибуции действий людей и агентов.
---

# Atlassian Agentic Multiplayer Protocol (AMP)

## Что это

AMP — описанная Atlassian совокупность пользовательских возможностей, технологий и паттернов для совместной работы людей и агентов. Официальная страница выделяет три области: сотрудничество в общей рабочей среде, видимость и атрибуцию участников, контекст и управление доступом.

Концепция опирается на Atlassian Platform, Teamwork Graph и MCP. Не является установленным независимым открытым сетевым протоколом: отдельная опубликованная спецификация, лицензия, версия и единые условия поставки в проверенных материалах не подтверждены. Название не связано с CrewAI AMP.

## Какую проблему решает

Команде важно понимать, кто подготовил артефакт, на какие требования он опирается и кто отвечает за его принятие. Платформенная видимость сама по себе не гарантирует корректность, безопасность или полноту атрибуции.

## Как используем

Пока не испытывали. Гипотеза: оценить документированные возможности отображения участников и связанного контекста на синтетических рабочих элементах. Начать с чтения и ручной проверки, без внешних интеграций, автоматизации действий и изменения прав. Уточнить доступность функций в конкретной редакции; не переносить заявления Cloud на Data Center.

## Альтернативы

- [Jira Cloud](../jira-cloud/README.md) и [Teamwork Graph](../../tools/teamwork-graph/README.md) — уже описанные компоненты экосистемы.
- [MCP](../../frameworks/model-context-protocol/README.md) и [A2A](../../frameworks/a2a-protocol/README.md) — отдельные интерфейсы интеграции, не эквивалент организационной концепции AMP.
- Собственный учёт участников, контекста и решений в действующем процессе.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-atlassian-amp.md) | Проверить видимость и атрибуцию | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная страница AMP](https://www.atlassian.com/platform/agentic-multiplayer-protocol).
- [AI PDLC Playbook](https://www.atlassian.com/blog/guides-research/ai-product-development-lifecycle-playbook).
- [Разбор источника](../../../docs/sources/atlassian-ai-pdlc-lessons.md).
