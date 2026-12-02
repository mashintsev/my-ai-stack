---
title: Apache APISIX
slug: apisix
category: tools
status: candidate
tags: [api-gateway, ai-gateway, reverse-proxy, dynamic-routing, kubernetes, open-source]
homepage: https://apisix.apache.org/
license: Apache-2.0
version_tested:
added: 2026-11-26
review_by: 2027-02-24
summary: Открытый API и AI gateway на NGINX/etcd с динамической маршрутизацией, hot-loaded plugins и Kubernetes ingress.
---

# Apache APISIX

## Что это

Cloud-native API gateway и top-level проект Apache Software Foundation под Apache-2.0.
Построен на NGINX и etcd, поддерживает динамические routes/upstreams/certificates,
hot-loading plugins, load balancing, canary release, authentication, rate limiting и
observability. Может работать на bare metal, в контейнерах и как Kubernetes ingress controller.

APISIX также предоставляет AI Gateway-сценарии: единый proxy к LLM providers, retries,
fallbacks и token-based rate limiting. Это не заменяет model-specific семантику LiteLLM:
маршрутизацию, стоимость, форматы API и учёт токенов следует проверять отдельно.

## Какую проблему решает

Позволяет менять маршруты и plugins без перезапуска gateway и централизовать API policies
для north-south и east-west traffic. Убирает необходимость вручную пересобирать конфигурацию
nginx при каждом изменении upstream или правила доступа.

## Место в текущем стеке

Более динамичная альтернатива [nginx](../nginx/) и ingress-точка для
[Kubernetes](../kubernetes/). Может использовать [Keycloak](../keycloak/) для auth,
[Prometheus](../prometheus/) для метрик и дополнять [LiteLLM](../../frameworks/litellm/)
на уровне сетевого AI Gateway, а не модельного реестра.

## Как используем

Пока не используем. Гипотеза — динамический route к внутреннему API, Keycloak authentication,
rate limit и обновление upstream без restart. Отдельно проверить LLM route и token limits.
Admin API authentication включить сразу: официальный quickstart отключает её для простоты.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **Apache APISIX** | Self-hosted/Kubernetes; Apache-2.0 | Динамические routes/plugins, AI Gateway и ingress | Эксплуатация NGINX/etcd и защита Admin API |
| nginx | Self-hosted; BSD-2-Clause | Простота, зрелость и предсказуемый reverse proxy | Динамический control plane требует дополнительных решений |
| Kong Gateway | Self-hosted/managed; Apache-2.0 OSS + enterprise | API management и богатая plugin-экосистема | Различия OSS/Enterprise и сложность эксплуатации |
| Traefik | Self-hosted/Kubernetes; MIT | Автоматический service discovery и cloud-native routing | Меньше встроенных API management и AI gateway-функций |
| Envoy | Self-hosted/Kubernetes; Apache-2.0 | Современный proxy, observability и service mesh | Более низкоуровневая и сложная конфигурация |

## Публичные референсы

- [Getting Started: route, plugin и Dashboard](https://apisix.apache.org/docs/apisix/getting-started/).
- [Репозиторий, архитектура и AI Gateway-сценарии](https://github.com/apache/apisix).
- [Каталог официальных plugins](https://apisix.apache.org/plugins/).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; quickstart создаёт route и включает rate limiting.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-apisix.md) | Пробовать Apache APISIX | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Официальная документация](https://apisix.apache.org/docs/).
- [Исходный код и лицензия](https://github.com/apache/apisix).
