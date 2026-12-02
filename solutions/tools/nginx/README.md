---
title: nginx
slug: nginx
category: tools
status: candidate
tags: [reverse-proxy, tls, load-balancing, api-gateway, self-hosted]
homepage: https://nginx.org/
license: BSD-2-Clause
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Зрелый reverse proxy и web server для TLS termination, маршрутизации, кэша и балансировки платформенных сервисов.
---

# nginx

## Что это

Open-source web server, reverse proxy, load balancer, API gateway и content cache под
2-clause BSD-like лицензией. Поддерживает TLS termination, маршрутизацию HTTP, rate limiting,
кэширование и балансировку upstreams. Коммерческие NGINX Plus и поддержка являются отдельными
продуктами F5.

Стабильность и возможности зависят от ветки stable/mainline и собранных модулей. Сам nginx
не обеспечивает SSO или авторизацию агентов: identity и политики подключаются отдельно.

## Какую проблему решает

Создаёт единую контролируемую точку входа к Wiki, трекеру, agent UI и API, скрывая внутреннюю
топологию сервисов. Позволяет централизовать TLS, ограничения и маршрутизацию без изменения
каждого приложения.

## Рекомендация презентации

На с. 9 презентации nginx назван входной точкой и слоем шифрования, на с. 11 — reverse proxy
с TLS в access/control plane, на с. 12 — компонентом маршрутизации REST/HTTPS. Это описание
роли, а не готовая безопасная конфигурация.

## Как используем

Пока не используем. Гипотеза — reverse proxy к двум internal services с отдельными domains,
TLS, security headers, rate limits и запретом прямого доступа к upstream. Проверить websocket
и streaming responses агентов, а не только обычные HTTP запросы.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **nginx** | Self-hosted; BSD-2-Clause | Зрелость, производительность и широкая документация | Ручная конфигурация; service discovery и identity отдельно |
| Traefik | Self-hosted; MIT | Автоматическая маршрутизация Docker/Kubernetes | Меньше привычных модулей и другая модель конфигурации |
| Envoy | Self-hosted; Apache-2.0 | Cloud-native proxy, observability и service mesh | Более сложная конфигурация для простого входа |
| Caddy | Self-hosted; Apache-2.0 | Автоматический HTTPS и компактная конфигурация | Меньше специализированных enterprise-интеграций |
| HAProxy | Self-hosted; GPLv2 | Зрелая балансировка и health checks | Меньше ориентация на web content и кэширование |

## Публичные референсы

- [Официальная документация](https://nginx.org/en/docs/).
- [Beginner's Guide](https://nginx.org/en/docs/beginners_guide.html).
- [Репозиторий, установка и лицензия](https://github.com/nginx/nginx).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; официальная документация содержит reverse proxy и TLS примеры.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-nginx.md) | Пробовать nginx | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Сайт nginx](https://nginx.org/).
- [Исходный код](https://github.com/nginx/nginx).
