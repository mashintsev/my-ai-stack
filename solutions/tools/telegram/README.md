---
title: Telegram
slug: telegram
category: tools
status: candidate
tags: [chat-ops, bot-api, notifications, long-polling, webhooks]
homepage: https://core.telegram.org/bots
license: Proprietary service; Bot API terms
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Внешний chat-канал для bot-уведомлений, действий и подтверждений через long polling или webhooks.
---

# Telegram

## Что это

Мессенджер с HTTP-based Bot API для отправки сообщений, получения updates и создания
интерактивных bot-сценариев. Получать события можно через long polling (`getUpdates`)
или webhooks; выбор влияет на сетевую топологию, доставку и эксплуатацию.

Telegram является внешним proprietary сервисом. Bot token даёт доступ к управлению ботом,
а сообщения и метаданные проходят через внешнюю инфраструктуру. Это не self-hosted chat-шина
и не вариант для контура, которому запрещена такая передача данных.

## Какую проблему решает

Даёт быстрый канал уведомлений и человеческих подтверждений без разработки отдельного UI.
Long polling упрощает локальный пилот без публичного endpoint, а webhook лучше подходит
для управляемого production-входа при наличии HTTPS.

## Рекомендация презентации

На с. 12 презентации Telegram показан как клиентский канал платформы, а long polling —
как протокол его интеграции. Презентация не описывает права бота, содержимое сообщений,
retention и допустимость передачи кода или транскриптов.

## Как используем

Пока не используем. Гипотеза — бот только для уведомлений и подтверждения нейтральных
событий без кода, секретов и персональных данных. Сравнить long polling и webhook,
ограничить чаты allowlist и не передавать необратимые действия без повторной проверки.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **Telegram** | External managed service; proprietary | Быстрый Bot API, long polling и доступность клиентов | Внешняя передача данных, token security и platform limits |
| Slack | Managed + Enterprise Grid; proprietary | Зрелый ChatOps и корпоративные интеграции | Стоимость, внешняя зависимость и условия тарифа |
| Microsoft Teams | Managed Microsoft 365; proprietary | Корпоративная identity и Microsoft-интеграции | Сложность app/Bot Framework и lock-in |
| Zulip | Self-hosted/cloud; Apache-2.0 | Темы, API и контроль собственного контура | Требует развёртывания и отдельной user adoption |

## Публичные референсы

- [Введение в Telegram bots](https://core.telegram.org/bots).
- [Bot API reference и `getUpdates`](https://core.telegram.org/bots/api#getupdates).
- [Официальное руководство по webhooks](https://core.telegram.org/bots/webhooks).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; официальная документация содержит сценарии Bot API.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-telegram.md) | Пробовать Telegram | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Telegram Bot API](https://core.telegram.org/bots/api).
- [Bot FAQ](https://core.telegram.org/bots/faq).
