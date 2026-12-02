---
id: ADR-nginx-0001
title: Пробовать nginx
status: proposed
date: 2026-11-25
supersedes:
superseded_by:
---

# ADR-nginx-0001: Пробовать nginx

## Контекст

Для internal platform services нужна единая TLS-точка входа и маршрутизация без открытия
upstreams. Дополнительно следует проверить streaming и WebSocket, характерные для agent UI.

## Рассмотренные варианты

1. **nginx** — зрелый reverse proxy; ручная конфигурация и отдельный identity-слой.
2. **Traefik / Envoy / Caddy** — автоматический HTTPS или cloud-native routing.
3. **Ничего не менять** — открытые порты отдельных приложений и разрозненный TLS.

## Решение

Предлагается пилот reverse proxy к двум сервисам с TLS, rate limits и закрытыми upstreams.
Конфигурацию оценивать тестами, включая streaming, а не только успешный HTTP response.

## Критерии успеха

- `task_success_rate` — все HTTP, WebSocket и streaming acceptance-тесты проходят.
- `human_interventions` — ручные изменения маршрутов и сертификатов фиксируются.
- `agent_time_per_task` — задержка proxy на согласованном тестовом сценарии измерена.
- Прямой доступ к upstream заблокирован; security headers и TLS checks проходят.

## Последствия

- Плюсы: зрелость, BSD-2-Clause, производительность и предсказуемость.
- Минусы / риски: ошибки конфигурации, сертификаты, timeouts и отсутствие встроенного SSO.
- Что нужно сделать: подготовить reference config и негативные network tests.

## Пересмотр

После пилота или при переходе на Kubernetes ingress/service mesh с иными требованиями.
