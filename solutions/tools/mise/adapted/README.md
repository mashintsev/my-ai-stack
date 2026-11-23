# Адаптация: mise

Артефакты, изменённые или созданные под наш процесс: конфиги, промпты,
скиллы, сабагенты, хуки, скрипты.

| Файл | Исходник | Что изменено и зачем |
|------|----------|----------------------|
| [`mise.toml`](mise.toml) | пример из README mise | Под стек пилота: JDK с явным вендором, Node + pnpm без Corepack, задачи `build`/`test`/`lint` как канонические команды для агента; Maven/Gradle — через wrapper, docker вне mise |
| [`claude-session-start-hook.json`](claude-session-start-hook.json) | хук из https://mise.jdx.dev/agents.html | Фрагмент `settings.json` проекта: активирует окружение mise для Bash агента, чтобы `JAVA_HOME` и `PATH` совпадали с проектом |

## Правила пилота

- `mise trust` — только для своих репозиториев; для чужих — `MISE_SAFE=1`.
- `mise.lock` коммитим; в CI — `mise lock --check`, `mise audit`.
- `minimum_release_age` не отключаем.
- `mise mcp` не подключаем (отдельное решение).
- В `AGENTS.md` проекта: «собирать и тестировать через `mise run build|test|lint`,
  не ставить инструменты глобально».
