---
title: CodeRabbit
slug: coderabbit
category: asdlc
status: candidate
tags: [ai-code-review, pull-requests, security-review, testing, git-platform]
homepage: https://docs.coderabbit.ai/
license: Proprietary
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Коммерческая платформа AI code review с PR triage, проверками, security scanning и Enterprise self-hosting.
---

# CodeRabbit

## Что это

Коммерческая платформа для review и проверки изменений в pull requests, IDE, CLI и chat.
Документация описывает AI reviews, очередь Triage, объяснение diff, Verify в изолированном
sandbox, Secure scanning и coding agent. Доступность конкретных функций зависит от тарифа
и интеграции, поэтому их нельзя считать единым бесплатным OSS-пакетом.

Self-hosted вариант запускает review agent в инфраструктуре клиента, но доступен только
Enterprise-клиентам с 500 или более user seats. Код и prompts всё равно передаются настроенному
LLM provider; self-hosting не означает обязательно полностью локальный inference.

## Какую проблему решает

Добавляет автоматический второй проход по растущему потоку agent-generated PR: контекстные
замечания, приоритизация, объяснение изменений и отдельные проверки до человеческого approve.
Человек сохраняет ответственность за merge и валидность замечаний.

## Место в текущем стеке

Работает после [Claude Code](../../agents/claude-code/) или
[Codex CLI](../../agents/codex-cli/) на уровне Git platform, а не заменяет harness.
[Promptfoo](../promptfoo/) и [Inspect AI](../inspect-ai/) оценивают модели и agents,
CodeRabbit — конкретные изменения кода. Собственные метрики `review_findings_valid` и
`review_time` позволяют проверить пользу.

## Как используем

Пока не используем. Гипотеза — shadow review на историческом наборе PR с независимой
разметкой замечаний, затем ограниченный live-пилот без auto-merge. До подключения проверить
тариф, передачу кода, доступы Git App и применимость self-hosted порога в 500 seats.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **CodeRabbit** | Cloud; Enterprise self-hosted; proprietary | PR review, triage, verify/security и широкие интеграции | Тарифные различия; self-host от 500 seats; LLM provider внешний |
| Qodo | Cloud/enterprise; proprietary | Review, tests и agentic development tooling | Нужно отдельно проверять deployment, качество и тариф |
| Greptile | Cloud/enterprise; proprietary | Codebase-aware PR review и поиск по коду | Зависимость от индексации и внешнего сервиса |
| Coding-agent + ручной review | Любой поддерживаемый harness | Гибкие правила без отдельной review platform | Нет готовой очереди, SLA и независимого второго контура |
| Обычные линтеры/CI | Self-hosted/managed; зависит от инструментов | Детерминированные и воспроизводимые проверки | Не понимают намерение изменения и сложный контекст |

## Публичные референсы

- [Официальная документация и обзор сценариев](https://docs.coderabbit.ai/).
- [Self-hosted архитектура, ограничения и требования](https://docs.coderabbit.ai/self-hosted/overview).
- [Сайт продукта](https://www.coderabbit.ai/).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; официальная документация содержит quickstart и hands-on guide.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-coderabbit.md) | Пробовать CodeRabbit | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений качества review нет.

## Ссылки

- [Документация](https://docs.coderabbit.ai/).
- [Self-hosted CodeRabbit](https://docs.coderabbit.ai/self-hosted/overview).
