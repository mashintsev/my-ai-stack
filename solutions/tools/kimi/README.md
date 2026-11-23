---
title: Kimi (Moonshot AI)
slug: kimi
category: tools
status: evaluating
tags: [model-provider, open-weight, coding-agent, anthropic-compatible-api, claude-code, moonshot]
homepage: https://www.kimi.com/code/docs/
license: модели K3 — Kimi K3 License (MIT-подобная с условиями); Kimi Code CLI — MIT
version_tested:
added: 2026-11-23
review_by: 2026-12-23
summary: Модели Kimi (K3, K3.1 Pro, открытые веса K3/K2.x) и агент Kimi Code CLI от Moonshot AI; есть Anthropic-совместимый endpoint для Claude Code.
---

# Kimi (Moonshot AI)

## Что это

Семейство LLM и инструментов для разработки от Moonshot AI.

**Модели** (на дату добавления):

- **K3.1 Pro** — флагман: «3T-class parameters … 1M-token context, with
  substantial gains in coding»; есть `-highspeed` вариант;
- **K3** — открытые веса: MoE, 2.8T параметров (104B активных), контекст 1M,
  MXFP4/MXFP8; лицензия **Kimi K3 License** — MIT-подобная, но для
  MaaS-бизнеса с выручкой > $20M/12 мес нужен отдельный договор, а продукты
  > 100M MAU или > $20M/мес должны показывать «Kimi K3» в UI; внутреннее
  использование под эти условия не попадает;
- **K2.x** (1T, открытые веса), в т.ч. K2.7-Code.

Цены API (за 1M токенов, platform.kimi.ai): K3.1 Pro — $2 вход / $10 выход /
$0.20 кэш; K3.1 Pro Highspeed — $4 / $20; K3 — $3 / $15. K3.1 Pro доступна
также через AWS Bedrock, Azure Foundry, Together и др.

**Kimi Code** — подписка (тарифы Go, Plus/Moderato, Pro/Allegretto; цены на
страницах не найдены): скользящее 5-часовое окно и месячная квота, общая для
CLI, VS Code, desktop и сторонних инструментов. **Kimi Code CLI** (`kimi`,
MIT, TypeScript): сабагенты coder/explore/plan, хуки, MCP, ACP для
Zed/JetBrains. Старый Python `kimi-cli` архивирован.

**С Claude Code**: Anthropic-совместимый endpoint `https://api.kimi.ai/coding/`
(международный) / `https://api.kimi.com/coding/` (Китай); `ANTHROPIC_BASE_URL`,
`ANTHROPIC_API_KEY`, `ANTHROPIC_MODEL=k3.1-pro`. Документация сама
предупреждает: преобразование протокола «может вызывать колебания качества»;
подмена User-Agent — нарушение условий; предлагаемый скрипт правит
`~/.claude.json` и `settings.json`, ключ хранится в открытом виде.

Заявления вендора о бенчмарках (K3, свой harness против чужих — не
сопоставимо напрямую): Terminal-Bench 2.1 — 88.3, DeepSWE — 67.5.

**Данные**: Open Platform — MOONSHOT AI PTE. LTD. (Сингапур), хранение на
серверах в Сингапуре; пользовательский контент может использоваться для
«training and refining our underlying technology»; хранится, пока активен
аккаунт. Условия подписки Kimi Code отдельно не проверены.

## Какую проблему решает

Дешевле frontier-моделей на агентных задачах (по ценам API), открытые веса
позволяют self-hosting; один ключ можно использовать в Claude Code и других
агентах — меньше зависимость от одного провайдера.

## Как используем

Kimi Code CLI установлен локально (2.7.2). Гипотеза: альтернативная модель
для некритичных задач и задач, где код может уходить внешнему провайдеру;
сравнение с основной моделью на одном наборе задач. Для кода с ограничениями
— только self-hosted открытые веса, не облачный API.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-kimi.md) | Использовать Kimi (Moonshot AI) | accepted |

## Результаты

См. [results.md](results.md).

## Ссылки

- Kimi Code (документация): https://www.kimi.com/code/docs/
- Kimi Code + Claude Code: https://www.kimi.com/code/docs/third-party-tools/claude-code.html
- Квоты подписки: https://www.kimi.com/code/docs/kimi-code/membership.html
- API-платформа: https://platform.kimi.ai/
- Политика конфиденциальности платформы: https://platform.kimi.ai/docs/agreement/userprivacy
- Kimi Code CLI: https://github.com/MoonshotAI/kimi-code
- Kimi K3 (веса, лицензия): https://github.com/MoonshotAI/Kimi-K3
- Модели на Hugging Face: https://huggingface.co/moonshotai
