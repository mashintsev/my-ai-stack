---
title: Keycloak
slug: keycloak
category: tools
status: candidate
tags: [identity, sso, oidc, oauth2, authorization, self-hosted]
homepage: https://www.keycloak.org/
license: Apache-2.0
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Self-hosted identity и access management с SSO, OIDC/OAuth2, federation и fine-grained authorization.
---

# Keycloak

## Что это

Open-source identity and access management под Apache-2.0. Обеспечивает single sign-on,
аутентификацию, user federation, управление пользователями и fine-grained authorization.
Приложения интегрируются через OpenID Connect, OAuth 2.0 и SAML; развёртывание возможно
в собственной инфраструктуре и контейнерах.

Keycloak является identity provider, а не просто auth proxy. Для защиты stateless apps
может использоваться вместе с reverse proxy, но federation, realms, clients, credentials
и политики доступа остаются отдельной эксплуатационной зоной.

## Какую проблему решает

Централизует вход и права для platform services и agent interfaces, не создавая отдельную
учётную систему в каждом приложении. Позволяет удерживать identity-контур внутри инфраструктуры
и связывать его с существующими каталогами пользователей.

## Рекомендация презентации

На с. 9 презентации Keycloak указан для единого входа и прав, на с. 11–12 — как SSO/OIDC
компонент access/control plane. Это подтверждает архитектурный сценарий, но не конкретную
настройку realms, ролей или политик.

## Как используем

Пока не используем. Гипотеза — отдельный realm, два OIDC clients с разными правами,
внешний identity source и проверка logout/revocation. До пилота определить RBAC-модель,
backup, HA, защиту admin console и требования к аудиту.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **Keycloak** | Self-hosted; Apache-2.0 | Зрелый IdP, SSO, federation и authorization | Сложность HA, upgrades и безопасной конфигурации |
| authentik | Self-hosted; open-source core + enterprise | Современный IdP и flows | Проверять редакцию и enterprise-функции |
| Dex + auth proxy | Self-hosted; Apache-2.0/MIT | Компактный OIDC connector для Kubernetes/cloud-native | Меньше встроенного user/admin management |
| Okta | Managed; proprietary | Зрелый workforce identity и интеграции | Внешняя зависимость, цена и data residency |
| Microsoft Entra ID | Managed; proprietary | Microsoft 365 и enterprise identity ecosystem | Lock-in и зависимость от облачного контура |

## Публичные референсы

- [Официальная документация](https://www.keycloak.org/documentation).
- [Репозиторий, quickstart и лицензия](https://github.com/keycloak/keycloak).
- [Официальные руководства](https://www.keycloak.org/guides).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; официальные guides содержат OIDC и deployment сценарии.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-keycloak.md) | Пробовать Keycloak | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Сайт Keycloak](https://www.keycloak.org/).
- [Исходный код](https://github.com/keycloak/keycloak).
