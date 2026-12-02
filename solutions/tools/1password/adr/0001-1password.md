---
id: ADR-1password-0001
title: Пробовать 1Password
status: proposed
date: 2026-11-26
supersedes:
superseded_by:
---

# ADR-1password-0001: Пробовать 1Password

## Контекст

Агентам и CI нужны секреты без plaintext в репозитории и prompts. 1Password предлагает быстрый
путь через Service Accounts и CLI, а Connect добавляет private REST API и кэш, но hosted control
plane и подписка требуют отдельной оценки.

## Рассмотренные варианты

1. **1Password** — знакомый vault и developer tooling; proprietary и hosted dependency.
2. **Vault / Infisical** — больше self-hosted контроля и другой operational cost.
3. **Ничего не менять** — environment files и ручная передача секретов с риском утечки.

## Решение

Предлагается пилот Service Account с read-only доступом к отдельному тестовому vault.
Сначала CLI secret references; Connect Server оценивать только при подтверждённой потребности
в REST API, кэше или меньшем числе hosted-запросов.

## Критерии успеха

- `task_success_rate` — все allowed/denied access и revocation тесты проходят.
- `human_interventions` — ручные операции provisioning и ротации измерены против baseline.
- `cost_per_task` — учитывает подписку и эксплуатацию выбранного варианта.
- Секреты отсутствуют в Git, prompt, логах и shell history; доступ ограничен тестовым vault.

## Последствия

- Плюсы: быстрый developer workflow, CLI, Service Accounts и Connect API.
- Минусы / риски: hosted control plane, квоты, token security и стоимость подписки.
- Что нужно сделать: определить vault boundaries, rotation, logging и break-glass процесс.

## Пересмотр

После пилота, перед выдачей production credentials или при развёртывании Connect Server.
