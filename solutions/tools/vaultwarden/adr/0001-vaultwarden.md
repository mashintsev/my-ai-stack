---
id: ADR-vaultwarden-0001
title: Пробовать Vaultwarden
status: proposed
date: 2026-11-26
supersedes:
superseded_by:
---

# ADR-vaultwarden-0001: Пробовать Vaultwarden

## Контекст

Для небольшого self-hosted vault нужен менее ресурсоёмкий вариант с готовыми клиентами.
Vaultwarden подходит для человеческих credentials, но его неофициальный статус и ограниченный
Public API не позволяют заранее считать его полноценной основой agent secrets automation.

## Рассмотренные варианты

1. **Vaultwarden** — лёгкий self-hosted Bitwarden-compatible server; API/enterprise ограничения.
2. **Bitwarden / 1Password** — официальная поддержка и более широкие функции за счёт ресурсов/цены.
3. **Ничего не менять** — hosted vault или существующий секретный контур.

## Решение

Предлагается пилот небольшого team vault за reverse proxy с 2FA и backup. Agent/API-сценарий
проводить только отдельными тестовыми секретами после подтверждения необходимых endpoints.

## Критерии успеха

- `task_success_rate` — все client sync, sharing, permission и revocation тесты проходят.
- `human_interventions` — ручные операции пользователей и восстановления измерены.
- `cost_per_task` — оценивает инфраструктуру и поддержку сравнительно с hosted baseline.
- Backup/restore подтверждён; production secrets не используются до завершения API/security checks.

## Последствия

- Плюсы: AGPL, небольшой footprint, self-hosted данные и Bitwarden clients.
- Минусы / риски: неофициальная совместимость, backup responsibility и ограниченный Public API.
- Что нужно сделать: настроить HTTPS, 2FA, backups и проверить требуемые client/API функции.

## Пересмотр

После пилота, перед agent automation или переходом от малой команды к enterprise identity.
