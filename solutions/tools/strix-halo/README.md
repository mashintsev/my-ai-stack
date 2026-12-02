---
title: AMD Strix Halo (Ryzen AI Max)
slug: strix-halo
category: tools
status: candidate
tags: [hardware, local-inference, unified-memory, amd, rocm, self-hosted]
homepage: https://ir.amd.com/news-events/press-releases/detail/1232/amd-announces-expanded-consumer-and-commercial-ai-pc-portfolio-at-ces
license: проприетарное железо; ROCm — open source
version_tested:
added: 2026-11-23
review_by: 2027-02-21
summary: x86-платформа AMD Ryzen AI Max (до 16 ядер Zen 5, iGPU 40 CU, до 128 ГБ общей памяти, до 96 ГБ под графику) для локального инференса крупных LLM.
---

# AMD Strix Halo (Ryzen AI Max)

> Категория `tools` условна: это железо. Тег `hardware` объединяет
> [Strix Halo](../strix-halo/), [Mac mini](../mac-mini/), [DGX Spark](../dgx-spark/).

## Что это

Strix Halo — кодовое имя серии AMD Ryzen AI Max / Max+ / Max PRO (анонс
CES 2025, доступность с Q1 2025). По пресс-релизу AMD:

- до 16 ядер Zen 5 (Max+ 395: 16C/32T, до 5.1 ГГц, 80 МБ кэша);
- iGPU до 40 вычислительных блоков RDNA 3.5 (Max+ 395 — Radeon 8060S);
- NPU XDNA 2 до 50 TOPS;
- «up to 128GB of unified memory with up to 96GB available for graphics»;
- cTDP 45–120 Вт.

Поставляется в мини-ПК, рабочих станциях и ноутбуках разных OEM (AMD
упоминает HP Z2 Mini G1a и ZBook Ultra G1a). Цена зависит от OEM.

Программный стек: ROCm 10.2.0 (матрица совместимости от 2026-08-26) включает
Ryzen AI Max+ 395 (gfx1151) для Ubuntu 24.04/26.04 и Windows 11; в таблице
AI-фреймворков (PyTorch, vLLM …) gfx1151 отдельно не назван. В той же матрице
есть Ryzen AI Max PRO 400 Series (Radeon 8065S, gfx1151) — статус преемника
в источниках не описан.

Не подтверждено первоисточниками (не пишем цифр): пропускная способность
памяти, скорость инференса конкретных моделей.

## Какую проблему решает

Крупным моделям нужен большой объём памяти, доступной GPU. Дискретные GPU с
таким объёмом дороги; общая память до 128 ГБ (96 ГБ под графику) позволяет
запускать крупные модели локально на одном компактном x86-устройстве —
без отправки кода и данных во внешний API и без поминутной оплаты.

## Как используем

Не используем. Гипотеза: локальный сервер инференса (llama.cpp / vLLM /
LM Studio) для задач, где код не должен уходить наружу, и для дешёвых
массовых задач (эмбеддинги, классификация, суммаризация) — рядом с
облачными frontier-моделями для основной агентной разработки, а не вместо них.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-strix-halo.md) | Пробовать AMD Strix Halo (Ryzen AI Max) | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- Пресс-релиз AMD (CES 2025): https://ir.amd.com/news-events/press-releases/detail/1232/amd-announces-expanded-consumer-and-commercial-ai-pc-portfolio-at-ces
- Страница Ryzen AI Max+ 395: https://www.amd.com/en/products/processors/laptop/ryzen/ai-300-series/amd-ryzen-ai-max-plus-395.html
- ROCm compatibility matrix: https://rocm.docs.amd.com/en/latest/compatibility/compatibility-matrix.html
