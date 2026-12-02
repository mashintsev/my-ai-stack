---
title: Zoekt
slug: zoekt
category: tools
status: candidate
tags: [code-search, context-retrieval, trigram-index, self-hosted, go]
homepage: https://github.com/sourcegraph/zoekt
license: Apache-2.0
version_tested:
added: 2026-11-23
review_by: 2027-02-21
summary: Быстрый триграммный поиск по исходному коду (regex, фильтры по репо/файлам/символам) для больших и многорепозиторных кодовых баз.
---

# Zoekt

## Что это

Поисковый движок для исходного кода: «Zoekt is a text search engine intended
for use with source code». Изначально `github.com/google/zoekt` (автор —
Han-Wen Nienhuys), с 2017 года поддерживается форком Sourcegraph. Open source
под Apache-2.0, написан на Go. Релизов и тегов в репозитории нет —
устанавливается с `main` (`go install …@latest`) или контейнером
`ghcr.io/sourcegraph/zoekt` (внутри бинарники, `git`, `universal-ctags`).

Как устроен:

- индекс n-грамм (n=3) со смещениями; regex — через извлечение литеральных
  подстрок и проверку кандидатов; индекс ≈ 3–3.5× размера корпуса;
- ранжирование с учётом кодовых сигналов: совпадение на определении символа
  (через ctags), в комментарии/строке; опционально BM25;
- до 64 веток на репозиторий.

Компоненты: `zoekt-index` (каталог), `zoekt-git-index` (git-репозиторий),
`zoekt-local-sync`, `zoekt-indexserver` (периодически забирает и
переиндексирует репозитории с code host), `zoekt-mirror-github`,
`zoekt-webserver` (веб-UI, JSON API `/api/search` с `-rpc`, gRPC API со
стримингом результатов), CLI `zoekt`.

Запросы: строки — регулярные выражения, неявный AND, `or`, `-` для отрицания,
скобки; фильтры `file:`/`f:`, `repo:`/`r:`, `branch:`, `sym:`.

Требования (FAQ): локальный SSD под индекс, RAM ≥ размер корпуса + 20%;
Universal ctags рекомендуется (без него хуже ранжирование).

Заявленные проектом цели (не проверены нами): «sub-50ms results on large
codebases, such as Android (~2G text) or Chrome» на одной машине.

**Интеграция с агентами**: официального MCP-сервера или агентной интеграции
в README и документации нет. Подключение к агенту — через CLI (`zoekt '<query>'`
из Bash) или через JSON/gRPC API собственной обёрткой.

## Какую проблему решает

Агент ищет контекст через `grep`/`rg` по рабочей копии. На больших кодовых
базах и при работе с многими репозиториями это медленно, возвращает много
шума и не видит код за пределами текущего checkout (соседние сервисы,
общие библиотеки). Zoekt даёт мгновенный индексированный поиск по всем
репозиториям с ранжированием определений символов — агент быстрее находит
нужные места и тратит меньше токенов на перебор вывода.

## Как используем

Пока не используем. Гипотеза:

- `zoekt-indexserver` + `zoekt-webserver` на одной машине/сервере индексирует
  все рабочие репозитории (основные ветки);
- агент вызывает поиск через CLI или тонкий MCP-обёртку над JSON API для
  кросс-репозиторных вопросов («где используется этот endpoint/класс»);
- локальный `rg` остаётся для поиска в текущем checkout (незакоммиченные
  изменения Zoekt не видит, пока не переиндексирует).

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-zoekt.md) | Пробовать Zoekt | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- Репозиторий: https://github.com/sourcegraph/zoekt
- Дизайн: https://github.com/sourcegraph/zoekt/blob/main/doc/design.md
- FAQ: https://github.com/sourcegraph/zoekt/blob/main/doc/faq.md
- Синтаксис запросов: https://github.com/sourcegraph/zoekt/blob/main/doc/query_syntax.md
- Исходный проект: https://github.com/google/zoekt
