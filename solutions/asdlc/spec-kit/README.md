---
title: Spec Kit
slug: spec-kit
category: asdlc
status: candidate
tags: [spec-driven-development, planning, coding-agent, workflows, quality-gates]
homepage: https://github.github.com/spec-kit/
license: MIT
version_tested:
added: 2026-11-25
review_by: 2027-02-23
summary: Открытый toolkit для spec-driven development, bug fixing и idea assessment с процессами, gates и agent integrations.
---

# Spec Kit

## Что это

Open-source toolkit под MIT для структурированной работы coding-агентов. Основной процесс
Spec-Driven Development ведёт от constitution и specification к plan, tasks, implementation
и convergence. Отдельные extensions покрывают bug fixing и evidence-based idea assessment.

Поддерживает integrations с разными агентами, templates, quality gates, hooks, workflows,
presets и bundles. Каталоги community components не являются аудитом или endorsement:
устанавливаемый код и источники нужно проверять отдельно.

## Какую проблему решает

Сохраняет намерение, решения и доказательства в версионируемых артефактах вместо потери
требований в chat history. Помогает повторять процесс и останавливать агента на проверках,
а не измерять результат только объёмом сгенерированного кода.

## Место в текущем стеке

Накладывается на [Claude Code](../../agents/claude-code/),
[Codex CLI](../../agents/codex-cli/) или другой поддерживаемый harness и использует
[Git](../../tools/git/) как источник истории. [OpenSpec](../openspec/) предлагает более
лёгкий iterative процесс, [BMad Method](../bmad-method/) — более широкую end-to-end методику.

## Как используем

Пока не используем. Гипотеза — одна небольшая feature с ручным review каждого артефакта
и одна bug-fixing задача с независимым воспроизведением симптома. Не запускать community
extensions без code review; сравнить с обычным prompt workflow по качеству и rework.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **Spec Kit** | Local CLI + coding-agent; MIT | Полный SDD, bug/assessment процессы, presets и gates | Больше артефактов и ceremony; community components требуют аудита |
| OpenSpec | Local CLI + agent skills; MIT | Лёгкий iterative workflow и brownfield changes | Stores beta; меньше формальных gates |
| BMad Method | Local installed method + agents; MIT | End-to-end AiDD и адаптируемая глубина процесса | Stable v6 и preview v7 различаются; больше методической настройки |
| Kiro | Proprietary IDE/service | Интегрированный spec-driven IDE workflow | Привязка к IDE и доступным моделям |
| Собственные templates | Git + любой агент | Минимум зависимостей и полный контроль | Нет готовых gates, integrations и convergence |

## Публичные референсы

- [Официальная документация и SDD walkthrough](https://github.github.com/spec-kit/).
- [Репозиторий, процессы и лицензия](https://github.com/github/spec-kit).
- [Примеры использования Spec Kit в самом проекте](https://github.com/github/spec-kit).

## Адаптация

Пока нет; см. [`adapted/`](adapted/).

## Примеры

Собственных примеров нет; официальный walkthrough ведёт feature до convergence.

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-spec-kit.md) | Пробовать Spec Kit | proposed |

## Результаты

См. [results.md](results.md). Собственных измерений нет.

## Ссылки

- [Документация](https://github.github.com/spec-kit/).
- [Исходный код](https://github.com/github/spec-kit).
