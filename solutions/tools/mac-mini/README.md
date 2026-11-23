---
title: Mac mini
slug: mac-mini
category: tools
status: candidate
tags: [hardware, local-inference, unified-memory, apple-silicon, clustering, self-hosted]
homepage: https://www.apple.com/mac-mini/
license: проприетарное железо
version_tested:
added: 2026-11-23
review_by: 2027-02-21
summary: Компактный Mac на Apple Silicon (M6 до 32 ГБ, M5 Pro до 64 ГБ общей памяти, 307 ГБ/с) для локального инференса небольших и средних LLM и кластеризации по Thunderbolt 5.
---

# Mac mini

> Категория `tools` условна: это железо. Тег `hardware` объединяет
> [Strix Halo](../strix-halo/), [Mac mini](../mac-mini/), [DGX Spark](../dgx-spark/).

## Что это

Настольный компьютер Apple. На дату добавления продаётся с M6 и M5 Pro
(по apple.com/mac-mini/specs):

| | M6 | M5 Pro |
|---|---|---|
| CPU | 12 ядер | 15 ядер (опц. 18) |
| GPU | 12 ядер, Neural Accelerators | 16 ядер (опц. 20) |
| Neural Engine | «Dual 16-core» | 16 ядер |
| Общая память | до 32 ГБ | до 64 ГБ |
| Пропускная способность памяти | 153–170 ГБ/с (по конфигурации) | 307 ГБ/с (170 ГБ/с в конфигурациях 24/32 ГБ) |
| Thunderbolt | 3× TB4 (40 Гбит/с) | 3× TB5 (120 Гбит/с) |
| SSD | до 2 ТБ | до 8 ТБ |

Общее: 2.5 GbE (опц. 10 GbE), макс. потребление 155 Вт. Цена на страницах
не найдена — уточнять в магазине.

Про AI Apple пишет: «fast, private, on-device inference»; упоминает Ollama,
LM Studio; для M5 Pro — Thunderbolt 5 «lets you turn a stack of Mac mini
devices into a cluster to run larger local AI models» (exo, LM Studio).

Если 64 ГБ мало — Mac Studio: M5 Max до 128 ГБ (до 614 ГБ/с), M5 Ultra до
512 ГБ (1.2 ТБ/с), 4× TB5, до 480 Вт.

## Какую проблему решает

Тихий, энергоэффективный локальный сервер инференса без отдельной GPU:
модели работают на общей памяти, код не уходит наружу. Объём памяти
(≤ 64 ГБ) ограничивает размер моделей — для крупных моделей нужен кластер
или Mac Studio.

## Как используем

Не используем. Гипотеза: M5 Pro / 64 ГБ как локальный сервер небольших и
средних моделей (эмбеддинги, автодополнение, классификация, суммаризация,
приватные задачи) через Ollama / LM Studio / MLX; при необходимости — кластер
по Thunderbolt 5 или переход на Mac Studio.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-mac-mini.md) | Пробовать Mac mini | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- Mac mini: https://www.apple.com/mac-mini/
- Характеристики: https://www.apple.com/mac-mini/specs/
- Mac Studio (характеристики): https://www.apple.com/mac-studio/specs/
