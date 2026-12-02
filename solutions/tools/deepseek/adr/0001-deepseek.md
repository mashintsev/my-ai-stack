---
id: ADR-deepseek-0001
title: Пробовать DeepSeek V4
status: proposed        # proposed | accepted | rejected | superseded
date: 2026-11-25
supersedes:
superseded_by:
---

# ADR-deepseek-0001: Пробовать DeepSeek V4

## Контекст

Whitepaper (с. 139) обобщённо рекомендует DeepSeek V4 self-hosted. Проверка
подтверждает MIT и веса для V4.1 Flash, тогда как V4 Pro представлен через API;
поэтому нужен точный выбор варианта.

## Рассмотренные варианты

1. **DeepSeek V4.1 Flash** — MIT, multimodal и self-hosted.
2. **DeepSeek V4 Pro** — hosted reasoning/agent вариант без подтверждённого self-hosting.
3. **GLM-5.2** — MIT и long-horizon coding.
4. **MiniMax M3** — multimodal с Community License.

## Решение

Предлагается пилот именно V4.1 Flash для self-hosted сценария; V4 Pro допускается
только как отдельный hosted контроль. Результаты между вариантами не переносятся.

## Критерии успеха

- В карточке развёртывания зафиксирован точный model ID и хеш весов.
- Качество, память и задержка измерены на целевом железе.
- Tool calls и multimodal проверены отдельными контрактными тестами.
- Сетевые вызовы соответствуют выбранному self-hosted/API контуру.

## Последствия

- Плюсы: открытая мультимодальная модель с длинным контекстом.
- Минусы / риски: большие ресурсы и путаница версий.
- Что нужно сделать: закрепить версию и провести воспроизводимый inference.

## Пересмотр

После пилота, не позднее 2027-02-23, или при смене доступных вариантов.
