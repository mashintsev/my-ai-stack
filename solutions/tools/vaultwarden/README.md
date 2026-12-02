---
title: Vaultwarden
slug: vaultwarden
category: tools
status: candidate
tags: [password-manager, secrets, self-hosted, bitwarden-compatible, open-source]
homepage: https://github.com/dani-garcia/vaultwarden
license: AGPL-3.0
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Лёгкий self-hosted Bitwarden-compatible сервер на Rust для личных и небольших командных vaults.
---

# Vaultwarden

## Что это

Неофициальная реализация Bitwarden Client API на Rust под AGPL-3.0. Совместима с официальными
Bitwarden clients и предоставляет personal/organization vaults, collections, sharing, groups,
event logs, 2FA, Send и admin backend. Рекомендуемый способ запуска — контейнерный образ с
постоянным volume и reverse proxy для HTTPS.

Проект не связан с Bitwarden, Inc. и ориентирован прежде всего на individuals, families и
небольшие организации. Enterprise-функции не являются приоритетом; Bitwarden Public API /
Organization API key реализован только частично для Directory Connector. Поэтому Vaultwarden
не следует считать полноценной заменой Secrets Automation для агентов.

## Какую проблему решает

Даёт лёгкий self-hosted менеджер паролей без ресурсоёмкого официального server stack.
Подходит для хранения человеческих и небольших командных credentials в собственном контуре
с использованием привычных клиентов.

## Место в текущем стеке

Self-hosted альтернатива [1Password](../1password/) для пользовательских vaults. Для machine
secrets и динамических credentials ближе [HashiCorp Vault](../vault/), а identity/SSO остаётся
задачей [Keycloak](../keycloak/). [nginx](../nginx/) или APISIX может обеспечить HTTPS-вход.

## Как используем

Пока не используем. Гипотеза — небольшой team vault за reverse proxy с 2FA, ограниченной
organization и отдельным backup. Для агентов сначала проверить API и token model на тестовых
секретах; production automation не строить на предположении полной Bitwarden API-совместимости.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **Vaultwarden** | Self-hosted; AGPL-3.0 | Лёгкий запуск, Bitwarden clients и основные vault-функции | Неофициальный сервер; Public API и enterprise-функции ограничены |
| Bitwarden | Cloud/self-hosted; open source + commercial | Официальные server, clients, поддержка и enterprise-функции | Больше ресурсов и редакционные различия |
| 1Password | Hosted + self-hosted Connect; proprietary | Пользовательский vault и зрелый Secrets Automation | Hosted control plane и подписка |
| Infisical | Cloud/self-hosted; open-source core + enterprise | Machine secrets и developer workflow | Меньше фокус на привычный Bitwarden client UX |
| HashiCorp Vault | Self-hosted/managed; source-available + commercial | Dynamic secrets, policies и machine integrations | Значительно сложнее для небольшого team vault |

## Публичные референсы

- [Репозиторий, возможности и container quickstart](https://github.com/dani-garcia/vaultwarden).
- [Wiki: поддерживаемые и отсутствующие функции](https://github.com/dani-garcia/vaultwarden/wiki).
- [Примеры reverse proxy](https://github.com/dani-garcia/vaultwarden/wiki/Proxy-examples).
- [Лицензия AGPL-3.0](https://github.com/dani-garcia/vaultwarden/blob/main/LICENSE.txt).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; официальный quickstart использует Docker/Podman и persistent volume.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-vaultwarden.md) | Пробовать Vaultwarden | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Исходный код](https://github.com/dani-garcia/vaultwarden).
- [Документация проекта](https://github.com/dani-garcia/vaultwarden/wiki).
