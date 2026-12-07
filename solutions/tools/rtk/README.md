---
title: RTK (Rust Token Killer)
slug: rtk
category: tools
status: adopted
tags: [claude-code, token-optimization, context-management, hooks, cli, rust]
homepage: https://www.rtk-ai.app
license: Apache-2.0 (CLI) + BUSL-1.1 (rtk-engine); rtk-oss — только Apache-2.0
version_tested: 1.2.1
added: 2026-11-22
review_by: 2027-02-23
summary: CLI-прокси на Rust, который через хук переписывает shell-команды агента и сжимает их вывод до попадания в контекст.
---

# RTK (Rust Token Killer)

## Что это

Один бинарник на Rust от команды rtk-ai, позиционируется как «cost reduction
engine for AI coding agents». Встаёт между агентом и shell: команда агента
(`git status`, `cargo test`, `ls` …) переписывается в `rtk <команда>`, RTK
запускает её и отдаёт модели отфильтрованный вывод.

Способы подключения (по README):

- **Хук** — для агентов с поддержкой хуков (Claude Code, Cursor, Codex, Gemini CLI).
  `rtk init --global` ставит `PreToolUse`-хук в `~/.claude/settings.json`,
  каждый вызов Bash переписывается автоматически.
- **Rules-файл** — для агентов без хуков (Windsurf, Cline и др.): модель
  просят самой предпочитать `rtk`-команды.
- **Pipelines** (`pipeline.toml`) — правила, расширяющие сжатие за пределы
  shell-вывода, в т.ч. отправку контента в объявленные модели (например,
  крупные чтения файлов — в более дешёвую модель).
- **rtk-proxy** — отдельный опциональный демон, работающий на уровне API-трафика
  (BUSL-1.1).

Полезные команды: `rtk gain` (статистика экономии, `--history`, `--daily`,
`--all --format json`), `rtk bypass <cmd>` (запуск без фильтра, учитывается в
`rtk gain`), `rtk discover`, `rtk init -g --uninstall`.

Модель распространения: CLI бесплатный, без аккаунтов и лимитов; production-
использование бесплатно, включая engine. Платный RTK Pro (Dev / Teams /
Business / Enterprise) — в т.ч. Shield (маскирование секретов и персональных
данных перед моделью). Телеметрия анонимная и выключена по умолчанию
(`rtk telemetry enable`), по заявлению вендора не собирает содержимое команд
и файлов.

Внимание: есть одноимённый несвязанный проект `rtk` (Rust Type Kit) —
проверять установку через `rtk gain`.

## Какую проблему решает

На каждом ходе агент отправляет модели весь накопленный контекст, а вывод
служебных команд (логи тестов, `git`, листинги) — значительная и в основном
шумовая его часть. Это стоимость токенов, расход контекстного окна и более
частая компакция. RTK режет этот шум до того, как он попадает в разговор.

Заявления вендора (не проверены нами):

- на переписываемых командах вывод уменьшается в среднем на 56%, на самых
  шумных — до 90%;
- накладные расходы < 20–25 мс на команду (на сайте и в README разные цифры);
- сам README оговаривает: «a 90% cut in command output is not a 90% cut in cost»,
  токены оцениваются как `bytes / 4`, проценты точнее абсолютных чисел;
- на сайте упоминается, что в части независимых сравнений RTK «did not come out ahead».

## Как используем

Принят (ADR-rtk-0002, 2026-11-23) — первый замер: −14.4% вывода команд, см. [results.md](results.md).

Установлен глобально в Claude Code (v1.2.1, режим хука `rtk hook claude`),
плюс инструкция для агента в глобальном `CLAUDE.md`: считать сжатый вывод
полным и использовать `rtk bypass`, только если вывод явно непригоден.

Границы (гипотеза, требует проверки в пилоте):

- применяем к интерактивной работе агента с shell;
- сторонние pipelines не ставим без чтения их файла — они могут отправлять
  код в другие модели;
- для диагностики, где важен полный вывод (падения тестов, CI-логи), —
  `rtk bypass`.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-rtk.md) | Пробовать RTK (Rust Token Killer) | superseded |
| [0002](adr/0002-adopt-rtk.md) | Принять RTK | accepted |

## Результаты

См. [results.md](results.md).

## Ссылки

- Сайт: https://www.rtk-ai.app
- Документация: https://www.rtk-ai.app/docs/
- Установка: https://www.rtk-ai.app/docs/getting-started/installation/
- Телеметрия: https://www.rtk-ai.app/docs/resources/telemetry/
- Репозиторий: https://github.com/rtk-ai/rtk
- Релизы: https://github.com/rtk-ai/rtk/releases
- Changelog: https://github.com/rtk-ai/rtk/blob/master/CHANGELOG.md
- RTK Pro: https://pro.rtk-ai.app/pricing

Внешний контекст: [Thoughtworks Technology Radar, Vol. 35](../../../docs/sources/thoughtworks-technology-radar-vol-35.md) — Naive context compression (Caution, № 44). Рекомендации автора не меняют наш статус или результаты.
Предупреждение касается безусловного сжатия: проверять сохранность существенного вывода, влияние на кэширование и полную стоимость принятой задачи, а не только число токенов.
