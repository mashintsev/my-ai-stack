---
id: ADR-openclaw-enterprise-0001
title: Пробовать OpenClaw Enterprise
status: proposed        # proposed | accepted | rejected | superseded
date: 2026-11-25
supersedes:
superseded_by:
---

# ADR-openclaw-enterprise-0001: Пробовать OpenClaw Enterprise

## Контекст

Whitepaper (с. 75) предлагает OpenClaw для мультитенантного корпоративного контура.
Официальная документация подтверждает control plane, но часть целевых возможностей
ещё не реализована. Нужно проверить фактические границы изоляции.

## Рассмотренные варианты

1. **OpenClaw Enterprise** — MIT и готовый multi-tenant control plane, но молодой
   проект с запланированными компонентами.
2. **Kubernetes + собственный control plane** — полный контроль при высокой стоимости
   разработки.
3. **LangGraph Platform** — готовый agent platform с привязкой к фреймворку.
4. **LiteLLM Gateway** — routing моделей и инструментов, но не полный agent lifecycle.

## Решение

Предлагается локальный пилот двух tenant namespace на k3d. Запланированные Tool
Gateway, Agent Identity, Model Registry, Router и shared context в требования пилота
не включать как существующие.

## Критерии успеха

- Пользователь одного tenant не читает и не изменяет ресурсы другого.
- Жизненный цикл агента воспроизводится через OCC без ручной настройки подов.
- Аудит фиксирует actor, действие и результат без секретов.
- Список реализованных функций сопоставлен с production-требованиями.

## Последствия

- Плюсы: открытая альтернатива собственной разработке control plane.
- Минусы / риски: незрелость отдельных контрактов, Kubernetes и Drivers.
- Что нужно сделать: негативные IAM-тесты и проверка выбранных Drivers.

## Пересмотр

После локального пилота, не позднее 2027-02-23, или при изменении implementation
status критичных компонентов.
