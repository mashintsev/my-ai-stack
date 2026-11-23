---
title: NVIDIA DGX Spark
slug: dgx-spark
category: tools
status: candidate
tags: [hardware, local-inference, unified-memory, nvidia, cuda, clustering, self-hosted]
homepage: https://www.nvidia.com/en-us/products/workstations/dgx-spark/
license: проприетарное железо и ПО (DGX OS, NVIDIA AI software stack)
version_tested:
added: 2026-11-23
review_by: 2027-02-21
summary: Настольный AI-суперкомпьютер NVIDIA на GB10 Grace Blackwell (128 ГБ общей памяти, 273 ГБ/с, CUDA-стек, кластер до 4 узлов по ConnectX-7).
---

# NVIDIA DGX Spark

> Категория `tools` условна: это железо. Тег `hardware` объединяет
> [Strix Halo](../strix-halo/), [Mac mini](../mac-mini/), [DGX Spark](../dgx-spark/).

## Что это

Компактная станция NVIDIA (150 × 150 × 50.5 мм, 1.2 кг) на суперчипе GB10
Grace Blackwell. По странице продукта:

- CPU: 20 ядер Arm (10× Cortex-X925 + 10× Cortex-A725);
- GPU: Blackwell, Tensor Cores 5-го поколения; «up to 1 PFLOP FP4» —
  теоретическое значение со sparsity;
- память: 128 ГБ LPDDR5x общей памяти (64 ГБ — только у OEM), 256 бит,
  **273 ГБ/с**;
- SSD до 4 ТБ с самошифрованием;
- сеть: ConnectX-7 (2× QSFP, до 200 Гбит/с), 10 GbE, Wi-Fi 7;
- блок питания 240 Вт, TDP GB10 140 Вт.

ПО: DGX OS (Ubuntu-based), CUDA-стек, NIM, NeMo, RAPIDS, PyTorch, Jupyter,
NVIDIA Sync, DGX Dashboard, плейбуки на build.nvidia.com/spark.

Кластер: до 4 систем; 2–3 — прямым QSFP-кабелем, 4 — через 200 GbE-коммутатор
(в описании HPC Developer Kit сказано про кольцо без коммутатора —
противоречие в источниках).

Заявления вендора о размере моделей: 1× 128 ГБ — до 200B параметров, 2× —
до 400B, 4× — до 700B.

OEM-версии: Acer Veriton GN100, ASUS Ascent GX10, Dell Pro Max, Gigabyte AI
TOP ATOM, HP ZGX Nano, Lenovo, MSI. Цена на страницах не указана
(NVIDIA Marketplace / OEM).

## Какую проблему решает

Локальная разработка, дообучение и инференс крупных моделей на том же
CUDA-стеке, что и в дата-центре: 128 ГБ общей памяти в настольном форм-факторе,
без отправки кода и данных во внешний API. Ограничение — пропускная
способность памяти (273 ГБ/с) влияет на скорость генерации крупных моделей.

## Как используем

Не используем. Гипотеза: локальный сервер инференса (vLLM / NIM) для
приватных задач и экспериментов с open-weight моделями, плюс площадка для
дообучения и оценки моделей на CUDA — рядом с облачными frontier-моделями
для основной агентной разработки.

## Адаптация

Что изменено относительно оригинала — см. [`adapted/`](adapted/).

## Примеры

См. [`examples/`](examples/).

## Решения

| ADR | Решение | Статус |
|-----|---------|--------|
| [0001](adr/0001-dgx-spark.md) | Пробовать NVIDIA DGX Spark | proposed |

## Результаты

См. [results.md](results.md).

## Ссылки

- Продукт и характеристики: https://www.nvidia.com/en-us/products/workstations/dgx-spark/
- User Guide: https://docs.nvidia.com/dgx/dgx-spark/
- Плейбуки: https://build.nvidia.com/spark
- HPC Developer Kit: https://blogs.nvidia.com/blog/dgx-spark-hpc-developer-kit-sc26/
