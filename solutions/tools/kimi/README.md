---
title: Kimi (Moonshot AI)
slug: kimi
category: tools
status: evaluating
tags: [llm, multimodal, long-context, openai-compatible, model-provider, open-weight, coding-agent, anthropic-compatible-api, claude-code, moonshot]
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

Семейство LLM и multimodal моделей Moonshot AI. Текущий hosted Kimi K3.1 Pro доступен через
Chat Completions, Responses и Messages API, поддерживает 1M-token context, native visual
understanding, tool calling и reasoning effort. API совместим с OpenAI и Anthropic SDK.

Open-weight модели Kimi существуют отдельно, но их веса, лицензии и требования inference
зависят от конкретного релиза. Нельзя переносить открытость одной модели на hosted K3.1 Pro
или всё семейство. Для production-пилота необходимо зафиксировать model ID и условия API.

## Какую проблему решает

Дешевле frontier-моделей на агентных задачах (по ценам API), открытые веса
позволяют self-hosting; один ключ можно использовать в Claude Code и других
агентах — меньше зависимость от одного провайдера.

## Рекомендация презентации

Kimi упомянут на с. 3 как сменная модель и включён в реестр провайдеров на с. 14.
Презентация не фиксирует версию. В карточке текущий K3.1 Pro описан по официальной документации,
а не приписан презентации задним числом.

## Как используем

Kimi Code CLI установлен локально (2.7.2). Гипотеза: альтернативная модель
для некритичных задач и задач, где код может уходить внешнему провайдеру;
сравнение с основной моделью на одном наборе задач. Для кода с ограничениями
— только self-hosted открытые веса, не облачный API.

Для сравнения K3.1 Pro фиксируем model ID, формат API, стоимость короткого и длинного контекста, время выполнения и результаты вызова инструментов.

## Альтернативы и сравнение

| Решение | Развёртывание и лицензия | Сильная сторона | Ограничение и зрелость |
|---|---|---|---|
| **Kimi** | Hosted API; proprietary; отдельные open-weight релизы | K3.1 Pro 1M, multimodal и два совместимых API-формата | Внешний API; лицензии и self-host зависят от версии |
| Claude API | Managed/cloud; proprietary | Зрелые agent/coding модели и Messages API | Региональные, ценовые и provider ограничения |
| GLM | Hosted и отдельные open weights; зависит от модели | Длинный контекст и self-hosted варианты | Различия версий, tooling и доступности |
| DeepSeek | Hosted API и отдельные open weights | Coding/reasoning варианты и open ecosystem | Не все версии открыты; качество зависит от deployment |
| OpenRouter | Managed gateway; proprietary | Доступ к Kimi и другим моделям через один маршрут | Дополнительный посредник и provider variance |

## Публичные референсы

- [Kimi API quickstart](https://platform.moonshot.ai/docs).
- [Актуальный список моделей](https://platform.moonshot.ai/docs/models).
- [Kimi K3.1 Pro: возможности и вызовы](https://platform.moonshot.ai/docs/guide/kimi-k3-1-pro-quickstart).
- [Официальные open-source проекты Moonshot AI](https://github.com/MoonshotAI).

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
