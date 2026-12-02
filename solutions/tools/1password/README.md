---
title: 1Password
slug: 1password
category: tools
status: candidate
tags: [secrets, credentials, service-accounts, cli, kubernetes, proprietary]
homepage: https://developer.1password.com/
license: Proprietary
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Коммерческий менеджер секретов с CLI, Service Accounts и self-hosted Connect API для apps и агентов.
---

# 1Password

## Что это

Коммерческая платформа управления паролями, credentials и секретами. Для автоматизации
предоставляет CLI с secret references, Service Accounts, SDK, CI/CD и Kubernetes integrations.
Service Accounts используют hosted 1Password API без дополнительных сервисов; Connect Server
развёртывается в инфраструктуре пользователя и предоставляет private REST API с локальным кэшем.

Self-hosted Connect не делает весь 1Password полностью on-prem: основной vault и account
остаются в сервисе 1Password, а Connect кэширует полученные данные в собственном контуре.
Service Accounts имеют квоты и rate limits; Connect уменьшает зависимость от повторных запросов
к hosted API, но требует эксплуатации дополнительного компонента.

## Какую проблему решает

Позволяет не хранить секреты в репозитории, prompt или plaintext config. Агенты и приложения
получают только разрешённые элементы через service account, CLI или Connect API, а люди
используют знакомый vault для управления доступом и ротации.

## Место в текущем стеке

Альтернатива [HashiCorp Vault](../vault/) при акценте на пользовательский vault и быстрый
developer workflow. Может выдавать секреты в [Kubernetes](../kubernetes/) и CI, а
[Keycloak](../keycloak/) решает отдельную задачу identity и SSO. Service account агента
не должен получать широкий доступ ко всем vaults.

## Как используем

Пока не используем. Гипотеза — отдельный vault для небольшого agent sandbox, service account
только с read access к тестовым секретам и запуск через CLI secret references. Connect Server
оценивать вторым этапом при необходимости REST API, кэша и меньшей hosted-зависимости.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **1Password** | Hosted + self-hosted Connect; proprietary | Пользовательский vault, CLI, Service Accounts и Connect API | Подписка и hosted control plane; Connect не полный on-prem |
| HashiCorp Vault | Self-hosted/managed; source-available + commercial | Dynamic secrets, policies, broad integrations и аудит | Больше эксплуатационной сложности |
| Infisical | Cloud/self-hosted; open-source core + enterprise | Developer-friendly secrets и self-hosted вариант | Проверять редакцию, HA и enterprise-функции |
| Doppler | Managed; proprietary | Быстрое управление environment secrets и integrations | Внешняя зависимость и hosted control plane |
| Bitwarden | Cloud/self-hosted; open source + commercial | Менеджер паролей и secrets с собственным deployment | Machine workflows зависят от редакции и интеграций |

## Публичные референсы

- [Secrets Automation: Service Accounts и Connect](https://developer.1password.com/docs/secrets-automation/).
- [Self-hosted Connect Server и REST API](https://developer.1password.com/docs/connect/).
- [1Password CLI и secret references](https://developer.1password.com/docs/cli/).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; официальные руководства содержат CLI и automation-сценарии.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-1password.md) | Пробовать 1Password | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [1Password Developer](https://developer.1password.com/).
- [Сайт 1Password](https://www.1password.com/).
