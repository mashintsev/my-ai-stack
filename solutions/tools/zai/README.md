---
title: Z.ai (GLM)
slug: zai
category: tools
status: evaluating
tags: [model-provider, open-weight, anthropic-compatible-api, claude-code, coding-plan, zhipu]
homepage: https://docs.z.ai
license: GLM-5 — Apache-2.0 по LICENSE в репозитории (на Hugging Face указана MIT)
version_tested:
added: 2026-11-23
review_by: 2026-12-23
summary: Модели GLM (GLM-5.x, открытые веса) от Z.ai и подписка GLM Coding Plan для Claude Code, Codex, Cline и других агентов через Anthropic-совместимый endpoint.
---

# Z.ai (GLM)

## Что это

Z.ai (Zhipu) — разработчик моделей GLM и подписки для агентной разработки.

**Модели**: в документации текущими названы GLM-5.4 (страницы Coding Plan) и
GLM-5.3 («latest flagship» в других разделах) — документация противоречива.

- GLM-5.3: 744B-A40B, FP8, контекст 1M, вывод до 128K, рассуждения всегда
  включены (`reasoning_effort`: low/high/max);
- GLM-5.3-Flash: 320B-A18B, гибридное sparse/linear внимание;
- GLM-5: от 355B (32B активных) до 744B (40B активных), DeepSeek Sparse
  Attention; лицензия — Apache-2.0 в LICENSE репозитория, MIT в карточке HF.

Цены API (за 1M токенов, вход / кэш / выход): GLM-5.3 — $1.4 / $0.26 / $4.4;
GLM-5.3-Flash — $0.15 / $0.03 / $0.50; GLM-5 — $1 / $0.2 / $3.2. Цена GLM-5.4
в прайсе не найдена.

**GLM Coding Plan**: тарифы Lite / Pro / Max, «Plans from $18/month» (цены
Pro и Max не подтверждены). С 2026-07-30 — кредиты: 5-часовой и недельный
лимит (Lite 2 000 / 10 000, Pro 12 000 / 60 000, Max 28 000 / 140 000), вне
пиковых часов — 50%. Только в официально поддерживаемых инструментах
(Claude Code, Codex, OpenCode, Cursor, Cline, Kilo Code, Roo Code, Droid и
др.); SDK и прочие клиенты могут быть ограничены. **Лицензия подписки —
только для одного физического лица**, передача и перепродажа запрещены.
Возвратов нет.

**С Claude Code**: `ANTHROPIC_BASE_URL=https://api.z.ai/api/anthropic`,
`ANTHROPIC_AUTH_TOKEN`, маппинг моделей через
`ANTHROPIC_DEFAULT_{OPUS,SONNET,HAIKU}_MODEL` (напр. `glm-5.4[1m]`,
`glm-5.3-flash[1m]`). Вспомогательные `npx @z_ai/coding-helper` и скрипт с
`cdn.bigmodel.cn` перезаписывают `~/.claude/settings.json`. Ключи для
индивидуальных планов, командных планов и API — разные.

Заявления вендора о бенчмарках: GLM-5.3 — «50% performance gain over
GLM-5.2» на собственном бенчмарке; GLM-5 — SWE-bench Verified 77.8.

**Данные**: оператор — JINGSHENG HENGXING TECHNOLOGY PTE.LTD (Сингапур),
обработка обычно в Сингапуре. Для индивидуальных пользователей Z.ai
оставляет право обрабатывать контент для улучшения сервисов и обучения
моделей; для API/enterprise — не обучает без явного согласия (DPA: контент
не хранится). Coding Plan — индивидуальная подписка, т.е. на неё, по нашему
прочтению, распространяются условия для индивидуальных пользователей.

## Какую проблему решает

Значительно более дешёвые модели для агентной разработки (по ценам API) с
работой в привычных агентах (Claude Code, Codex) без смены инструмента;
открытые веса — возможность self-hosting.

## Как используем

Не используем. Гипотеза: альтернативная модель в Claude Code для
некритичных задач; командное использование — только через API-ключи
(Coding Plan лицензирован на одного человека); код с ограничениями — только
на self-hosted открытых весах.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-zai.md) | Использовать Z.ai (GLM) | accepted |

## Результаты

См. [results.md](results.md).

## Ссылки

- Документация: https://docs.z.ai
- GLM Coding Plan: https://docs.z.ai/devpack/overview.md
- Claude Code: https://docs.z.ai/devpack/tool/claude.md
- Поддерживаемые инструменты: https://docs.z.ai/devpack/tool/others.md
- Цены API: https://docs.z.ai/guides/overview/pricing.md
- Политика конфиденциальности: https://docs.z.ai/legal-agreement/privacy-policy.md
- GLM-5 (веса, лицензия): https://github.com/zai-org/GLM-5
- Модели на Hugging Face: https://huggingface.co/zai-org

Внешняя оценка: [Thoughtworks Technology Radar, Vol. 35](../../../docs/sources/thoughtworks-technology-radar-vol-35.md), Assess для семейства GLM (позиция 93). Не означает результаты собственного пилота.
