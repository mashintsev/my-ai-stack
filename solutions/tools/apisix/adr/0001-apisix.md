---
id: ADR-apisix-0001
title: Пробовать Apache APISIX
status: proposed
date: 2026-11-26
supersedes:
superseded_by:
---

# ADR-apisix-0001: Пробовать Apache APISIX

## Контекст

Для динамических agent и platform APIs нужны маршрутизация без restart, единые auth/rate-limit
политики и Kubernetes ingress. Статический nginx проще, но требует дополнительного control plane;
LiteLLM решает только часть model-specific маршрутизации.

## Рассмотренные варианты

1. **Apache APISIX** — динамический API/AI gateway; эксплуатация etcd и Admin API security.
2. **nginx / Kong / Traefik** — более простой proxy либо другой API management подход.
3. **Ничего не менять** — статические конфигурации proxy и отдельные policies в приложениях.

## Решение

Предлагается пилот одного internal API с Keycloak auth, rate limit и hot update upstream.
Отдельный AI Gateway-сценарий рассматривать только после базовых security/recovery проверок.

## Критерии успеха

- `task_success_rate` — все route, auth, rate-limit и hot-update acceptance-тесты проходят.
- `human_interventions` — ручные операции обновления и восстановления измерены против nginx baseline.
- `agent_time_per_task` — дополнительная задержка proxy измерена на согласованном сценарии.
- Несанкционированный Admin API недоступен; etcd backup/restore и recovery подтверждены.

## Последствия

- Плюсы: Apache-2.0, hot updates, plugins, Kubernetes ingress и AI Gateway-сценарии.
- Минусы / риски: etcd operations, Admin API, plugin compatibility и сложность отладки.
- Что нужно сделать: включить Admin auth, определить backup, RBAC и failure matrix.

## Пересмотр

После пилота или при переходе к production AI routes с реальными provider credentials.
