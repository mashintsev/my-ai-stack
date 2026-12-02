---
title: OpenClaw Enterprise
slug: openclaw-enterprise
category: orchestration
status: candidate
tags: [agent-control-plane, multi-tenant, governance, kubernetes, open-source, aipdlc]
homepage: https://docs-enterprise.openclaw.org/
license: MIT
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Открытый multi-tenant control plane для развёртывания и управления агентами в собственном контуре.
---

# OpenClaw Enterprise

## Что это

Open-source vendor-neutral платформа управления агентами. OpenClaw Control Plane
(OCC) добавляет мультитенантность, IAM, жизненный цикл ресурсов и границы
безопасности. Развёртывается локально и в Kubernetes, использует PostgreSQL и
Drivers для инфраструктуры.

Это не единый многопользовательский agent gateway: OCC управляет отдельными
single-agent runtimes. Часть целевой архитектуры — Tool Gateway, Agent Identity,
Model Registry, Router и shared context — на дату проверки ещё запланирована.

## Какую проблему решает

Нескольким командам нужны раздельные агенты, политики и аудит без самостоятельного
создания control plane для каждой инсталляции. Платформа централизует желаемое
состояние и авторизацию, оставляя инфраструктуру Drivers.

## Рекомендация whitepaper

Раздел 4.2, с. 75, называет корпоративный шлюз OpenClaw альтернативной архитектурой
для мультитенантных организаций: изоляция арендаторов, аудит и RBAC в обмен на
операционную сложность. Официальная документация OpenClaw Enterprise подтверждает
этот класс решения, но также фиксирует незавершённые компоненты — их нельзя
считать уже работающими.

## Как используем

Пока не используем. Возможный пилот — два tenant namespace с отдельными агентами,
проверка авторизации и изоляции на локальном k3d. Сопоставить требования именно с
реализованными функциями, а не целевой схемой.

## Связь с workflow engines

OpenClaw Control Plane управляет ресурсами отдельных агентов, но не заменяет внутренний
workflow. [LangGraph](../langgraph/), [CrewAI](../crewai/) и
[Microsoft Agent Framework](../microsoft-agent-framework/) описывают agent execution,
а [Temporal](../temporal/) — восстанавливаемые длительные процессы вокруг них. Такое
сочетание требует отдельной проверки границ состояния и ответственности.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение |
|---|---|---|---|
| **OpenClaw Enterprise** | Self-hosted / Kubernetes; MIT | Multi-tenant control plane и открытая Driver-модель | Молодой проект, часть архитектуры запланирована |
| Kubernetes + собственный control plane | Self-hosted; Apache-2.0 и собственный код | Максимум контроля над контрактами и изоляцией | Стоимость разработки и поддержки |
| LangGraph Platform | Managed / self-hosted enterprise | Деплой и управление LangGraph-агентами | Коммерческие условия и привязка к фреймворку |
| LiteLLM Gateway | Self-hosted; MIT core | Модели, MCP/A2A, бюджеты и routing | Не полноценный multi-tenant agent lifecycle control plane |

## Публичные референсы

- [Официальное введение и варианты установки](https://docs-enterprise.openclaw.org/).
- [Локальный quickstart](https://docs-enterprise.openclaw.org/guides/quickstart/).
- [Архитектура с явным статусом реализованных и запланированных функций](https://docs-enterprise.openclaw.org/design/).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; публичный quickstart указан выше.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-openclaw-enterprise.md) | Пробовать OpenClaw Enterprise | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [AI-Disrupt PDLC whitepaper, раздел 4.2, с. 75](https://aipdlc.ru/documents/ru/whitepaper_full_ru.pdf).
- [Репозиторий и лицензия](https://github.com/openclaw/openclaw-enterprise).
