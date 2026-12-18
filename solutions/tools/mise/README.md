---
title: mise
slug: mise
category: tools
status: adopted
tags: [dev-environment, java, node, toolchain, task-runner, mcp, claude-code, hooks, cli, rust]
homepage: https://mise.jdx.dev
license: MIT
version_tested: "2026.12.7"
added: 2026-11-22
review_by: 2027-03-14
summary: Менеджер версий dev-инструментов, переменных окружения и задач из одного mise.toml — с MCP-сервером и хуком для Claude Code.
---

# mise

## Что это

mise (mise-en-place, «meez») — CLI на Rust от jdx, open source под MIT.
По одному `mise.toml` в проекте ставит инструменты нужных версий (`[tools]`),
выставляет переменные окружения (`[env]`, в т.ч. `.env`) и запускает задачи
(`[tasks]` с зависимостями). Дополнительно умеет настраивать машину
(`mise bootstrap`, `mise dot apply`).

- **Источники инструментов**: GitHub releases, aqua, cargo, npm, PyPI, go,
  gem, http, vfox и др.; в реестре 1000+ инструментов.
- **Активация**: shell-хук (инструменты проекта попадают в `PATH` при входе
  в каталог), шимы — для редакторов и скриптов без shell-инициализации,
  `mise exec` — для скриптов и контейнеров.
- **Релизы**: календарное версионирование, «several times a week»
  (последний стабильный на дату добавления — v2026.11.12).

Интеграция с агентами:

- **`mise mcp`** — локальный MCP-сервер (stdin/stdout, без сетевого порта).
  Ресурсы `mise://tools`, `mise://tasks`, `mise://env`, `mise://config`;
  инструменты `list_commands`, `run_task`, `install_tool`. Подключение:
  `claude mcp add mise -- mise --cd /abs/path mcp`.
- **Хук SessionStart для Claude Code** — дописывает
  `eval "$(mise hook-env -s bash)"` в `$CLAUDE_ENV_FILE`, чтобы Bash агента
  видел инструменты и env проекта. Документация называет его протестированным;
  для Codex аналог «has not been tested». Отдельного «агентного режима» нет.

Безопасность (по документации):

- конфиг проекта может исполнять код и грузится только после `mise trust`
  (в CI считается доверенным); `MISE_SAFE=1` — режим без исполнения задач;
- проверка загрузок зависит от бэкенда (checksum, GitHub attestations,
  cosign/minisign/SLSA для aqua); `mise.lock` фиксирует версии, checksum и
  provenance, `mise lock --check` — проверка в CI офлайн;
- `minimum_release_age` — по умолчанию 24 ч для всех бэкендов;
- `mise audit` — сверка версий с OSV.dev (отправляются только имена и
  версии инструментов);
- `mise://env` может содержать секреты; `run_task` выполняет команды с
  правами пользователя и выставляет `MISE_YES=1`.

## Какую проблему решает

Агент запускает команды в окружении, которое не совпадает с проектом:
другая версия Node/Python/Go, нет нужной утилиты, не загружены переменные
окружения. Отсюда ложные падения сборки и тестов, попытки агента «чинить»
окружение (глобальные установки, смена версий) и лишние ходы. mise делает
окружение проекта декларативным и воспроизводимым — одинаковым для человека,
агента и CI, — а задачи дают агенту короткие стабильные команды вместо
длинных инструкций в `CLAUDE.md`.

## Как используем

Принят для управления версиями CLI. В пилоте остаётся стек Java +
Maven/Gradle, Node.js + npm/pnpm, Docker (детали и ограничения — в ADR).
Стартовые конфиги — в [`adapted/`](adapted/). Схема:

- `mise.toml` в репозиториях с инструментами, env и основными задачами
  (`build`, `test`, `lint`), `mise.lock` в git;
- хук SessionStart в Claude Code вместо инструкций «как поднять окружение»;
- `AGENTS.md` ссылается на `mise run <task>` как на канонические команды;
- `mise mcp` — опционально и только для доверенных проектов: он даёт агенту
  чтение env (секреты) и запуск задач без подтверждений.

Не применяем: как замену контейнерам/devcontainer для изоляции — mise не
песочница.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-mise.md) | Пробовать mise | superseded |
| [0002](adr/0002-adopt.md) | Принять mise для управления версиями CLI | accepted |

## Результаты

См. [results.md](results.md).

## Ссылки

- Сайт и документация: https://mise.jdx.dev
- Репозиторий: https://github.com/jdx/mise
- Релизы: https://github.com/jdx/mise/releases
- MCP-сервер: https://mise.jdx.dev/mcp.html
- Coding agents: https://mise.jdx.dev/agents.html
- Безопасность: https://mise.jdx.dev/security.html
- Установка: https://mise.jdx.dev/installing-mise.html
- Бэкенды: https://mise.jdx.dev/dev-tools/backends/

Внешний контекст: [Thoughtworks Technology Radar, Vol. 35](../../../docs/sources/thoughtworks-technology-radar-vol-35.md) — mise (Adopt, № 68). Рекомендации автора не меняют наш статус или результаты.
