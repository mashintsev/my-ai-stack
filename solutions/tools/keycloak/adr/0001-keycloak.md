---
id: ADR-keycloak-0001
title: Пробовать Keycloak
status: proposed
date: 2026-11-25
supersedes:
superseded_by:
---

# ADR-keycloak-0001: Пробовать Keycloak

## Контекст

Платформенным сервисам и agent UI нужны единый вход и централизованные права. Собственная
аутентификация в каждом приложении усложняет revocation и аудит, а managed IdP подходит
не каждому on-prem контуру.

## Рассмотренные варианты

1. **Keycloak** — зрелый self-hosted IdP; сложность эксплуатации и настройки.
2. **authentik / managed IdP** — другой баланс UX, deployment и внешней зависимости.
3. **Ничего не менять** — локальные учётные записи в каждом сервисе.

## Решение

Предлагается изолированный пилот realm с двумя OIDC clients и разными ролями.
Production migration пользователей не входит в этот этап.

## Критерии успеха

- `task_success_rate` — 100% тестов login, role mapping, logout и revocation.
- `human_interventions` — ручные операции onboarding фиксируются для оценки эксплуатации.
- `cost_per_task` — оценивается стоимость поддержки тестового identity-контура.
- Негативные тесты не дают доступа без требуемой роли; backup/restore realm подтверждён.

## Последствия

- Плюсы: Apache-2.0, self-hosted SSO, federation и централизованные политики.
- Минусы / риски: HA, admin security, upgrades и ошибки role mapping.
- Что нужно сделать: определить RBAC, threat model, backup и тестовые clients.

## Пересмотр

После пилота или перед интеграцией production users и критичных сервисов.
