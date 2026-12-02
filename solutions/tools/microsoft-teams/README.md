---
title: Microsoft Teams
slug: microsoft-teams
category: tools
status: candidate
tags: [chat-ops, agent-interface, collaboration, ag-ui, aipdlc]
homepage: https://www.microsoft.com/microsoft-teams/
license: Proprietary
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Корпоративная chat-поверхность для агентных уведомлений, действий и подтверждений в контуре Microsoft 365.
---

# Microsoft Teams

## Что это

Облачная платформа совместной работы Microsoft с каналами, сообщениями,
приложениями, ботами и адаптивными карточками. Может служить адаптером между
пользователем и агентным backend.

## Какую проблему решает

Позволяет встроить длительные агентные процессы в существующую корпоративную
коммуникацию и идентичность Microsoft 365, не требуя от пользователя отдельного
агентного интерфейса.

## Рекомендация whitepaper

Раздел 4.1, с. 72–73, предлагает Slack/Teams с AG-UI как agent-first поверхности.
Документ не требует Teams именно для классических coding-агентов: те остаются в
IDE, CLI и headless-режиме.

## Как используем

Пока не используем. Возможный пилот — уведомления о состоянии и подтверждение
действий через Adaptive Cards; проверить требования к данным и отсутствие секретов
в каналах.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение |
|---|---|---|---|
| **Microsoft Teams** | Managed cloud; proprietary | Microsoft 365, идентичность, Adaptive Cards | Нет self-hosted, сложная модель приложений |
| Slack | Managed cloud; proprietary | Простая разработка ChatOps и широкая экосистема | Нет self-hosted |
| Mattermost | Self-hosted / cloud; open-source и commercial | Контроль данных и кастомные интеграции | Собственная эксплуатация |
| Zulip | Self-hosted / cloud; Apache-2.0 | Темы внутри каналов и открытый API | Меньше готовых enterprise-интеграций |

## Публичные референсы

- [Официальная платформа разработки Teams](https://learn.microsoft.com/microsoftteams/platform/).
- [Создание бота](https://learn.microsoft.com/microsoftteams/platform/bots/what-are-bots).
- [Adaptive Cards](https://adaptivecards.io/).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; публичные руководства указаны выше.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-microsoft-teams.md) | Пробовать Microsoft Teams | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [AI-Disrupt PDLC whitepaper, раздел 4.1, с. 72–73](https://aipdlc.ru/documents/ru/whitepaper_full_ru.pdf).
- [Microsoft Teams документация](https://learn.microsoft.com/microsoftteams/).
