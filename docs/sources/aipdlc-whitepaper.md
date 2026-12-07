# AI-Disrupt PDLC — разбор полного руководства

- **Источник:** [AI-Disrupt PDLC. Инженерия намерения. Новая архитектура генеративной разработки ПО](https://aipdlc.ru/documents/ru/whitepaper_full_ru.pdf).
- **Тип:** публичное методологическое руководство, PDF, 154 страницы.
- **Библиографическая атрибуция:** К. А. Меньшов; правообладатель — ПАО Сбербанк (с. 2, публичная атрибуция источника).
- **Дата проверки:** 2026-12-07. Метаданные PDF указывают создание 25 ноября 2026 г.; это не подтверждённая дата публикации.
- **Границы проверки:** текст извлечён из всего PDF; предметно сверены архитектурные разделы, критерии завершения, технический стек и российская референс-карта. Не все количественные утверждения, внешние ссылки и перечисленные рыночные продукты проверены независимо. Разбор не является полной верификацией руководства.

## Основные идеи и их отношение к стеку

| Раздел и страницы | Вывод для каталога |
|---|---|
| 1, с. 11–26 | Измерять эффект на уровне получения результата, а не только скорость написания кода. |
| 2, с. 27–52 | Разделять продуктовую постановку и исполнение; проверять результат, контекст и объём полномочий отдельно. |
| 3, с. 53–69 | Обучать команду формулировать критерии, проверять результаты и работать с ограничениями автоматизации. |
| 4, с. 70–95 | Учитывать внутреннюю платформу разработки как совокупность независимых возможностей с явными владельцами; отделить модель, контекст, интерфейс и исполнение. |
| 5, с. 96–110 | Включать управленческие ограничения, аудит и затраты в оценку платформы. |
| 6, с. 111–123 | Оценивать качество, скорость, стоимость и надёжность совместно с результатом для пользователя. |
| 7, с. 124–136 | Проверять гипотезы небольшими пилотами, не считать переход к более сложной агентности целью сам по себе. |
| 8, с. 137–148 | Проверять доступность моделей и платформ, условия размещения данных и локального развёртывания отдельно от функциональных характеристик. |

## Сверка компонентов

| Компонент или идея | Роль / основание | Действие и карточки |
|---|---|---|
| AI-Disrupt PDLC | Сквозная методология, с. 27–30 | Создана: [AI-Disrupt PDLC](../../solutions/practices/ai-disrupt-pdlc/README.md). |
| Evidence Bundle | Свидетельства приёмки, с. 48–49 | Создана: [Evidence Bundle](../../solutions/practices/evidence-bundle/README.md). |
| SDD | Спецификация и критерии результата, с. 29–30 | Уже есть реализации подхода: [Spec Kit](../../solutions/asdlc/spec-kit/README.md), [OpenSpec](../../solutions/asdlc/openspec/README.md). |
| Длинные сессии | Сохранение состояния, с. 46–48 | [Длинный цикл агента](../../solutions/practices/long-horizon-agent-loop/README.md); добавлена ссылка на руководство. |
| Eval-driven development | Проверка качества и поведения, с. 48–49 | [Agent Eval Loop](../../solutions/asdlc/agent-eval-loop/README.md), [Inspect AI](../../solutions/asdlc/inspect-ai/README.md); существующие инструменты, не тождественные методике. |
| Инфраструктура | Вычисления, секреты, хранение, с. 72 | Уже покрыта: [Kubernetes](../../solutions/tools/kubernetes/README.md), [Vault](../../solutions/tools/vault/README.md), [PostgreSQL](../../solutions/tools/postgresql/README.md), [Redis](../../solutions/tools/redis/README.md), [S3](../../solutions/tools/amazon-s3/README.md). |
| Контекст и знания | Граф, семантический поиск, рабочее состояние, с. 72 | Уже покрыты: [Neo4j](../../solutions/tools/neo4j/README.md), [Qdrant](../../solutions/tools/qdrant/README.md), [Weaviate](../../solutions/tools/weaviate/README.md), [Redis](../../solutions/tools/redis/README.md), [Git](../../solutions/tools/git/README.md). |
| Рабочие поверхности | CLI, IDE, чаты, с. 72–73 | Уже покрыты: [Cursor](../../solutions/tools/cursor/README.md), [Claude Code](../../solutions/agents/claude-code/README.md), [VS Code](../../solutions/tools/visual-studio-code/README.md), [Slack](../../solutions/tools/slack/README.md), [Teams](../../solutions/tools/microsoft-teams/README.md). |
| Шлюз моделей и протоколы | Абстрагирование провайдера, интерфейсы, с. 72–73, 82 | Уже покрыты: [LiteLLM](../../solutions/frameworks/litellm/README.md), [MCP](../../solutions/frameworks/model-context-protocol/README.md), [A2A](../../solutions/frameworks/a2a-protocol/README.md), [AG-UI](../../solutions/frameworks/ag-ui/README.md). |
| Реестр спецификаций, оценок и управление | Возможности IDP, с. 82–86 | Концептуальные компоненты, не отдельные продукты; сопоставлены с методологией и существующими практиками. |
| Контроль и экономика | Управление полномочиями и стоимостью, с. 87–110 | Уже есть [политики действий](../../solutions/practices/agent-action-policy/README.md), [экономика агента](../../solutions/practices/agent-unit-economics/README.md). |
| Наблюдаемость | Метрики, панели, трассировки, с. 109 | Уже есть [Prometheus](../../solutions/tools/prometheus/README.md), [Grafana](../../solutions/tools/grafana/README.md), [Jaeger](../../solutions/tools/jaeger/README.md), [OpenTelemetry](../../solutions/frameworks/opentelemetry/README.md). |
| Отечественные модели | Рыночные примеры, с. 139 | Уже есть [GigaChat](../../solutions/tools/gigachat/README.md), [YandexGPT](../../solutions/tools/yandexgpt/README.md), [T-Pro](../../solutions/tools/t-pro/README.md), [Cotype Pro](../../solutions/tools/cotype-pro/README.md). |
| Локальные модели | Рыночные примеры, с. 139 | Уже есть [DeepSeek](../../solutions/tools/deepseek/README.md), [GLM](../../solutions/tools/glm/README.md), [Qwen](../../solutions/tools/qwen/README.md), [MiniMax](../../solutions/tools/minimax/README.md). Версии из PDF не подтверждены. |
| Альтернативы терминальных агентов | С. 145 | Уже есть [Aider](../../solutions/agents/aider/README.md), [OpenHands](../../solutions/agents/openhands/README.md), [Codex CLI](../../solutions/agents/codex-cli/README.md). |
| Рыночная карта локализации | С. 145–146: IDE, CLI, планирование, QA, прототипирование, SRE | GigaIDE/GigaCode, SourceCraft, GitVerse, Milvus, Kaiten, Allure TestOps, Qase, SonarQube, Playwright, VictoriaMetrics, Zabbix и другие перечислены как примеры рынка, а не обязательные составные части IDP. Требуют отдельной проверки первоисточников перед внесением; здесь не утверждается их эквивалентность. |

## Ограничения и дальнейшие решения

Руководство предлагает референсную архитектуру и дорожную карту, а не доказывает эффект каждого компонента. Прогнозы, оценки зрелости, версии моделей, показатели экономии и регуляторные оценки не перенесены в карточки как установленные факты. Для выбора состава платформы нужны собственные замеры и проверка условий использования. Новые карточки имеют статус candidate; ADR предложены, внедрение не утверждено.

## Дополняющие источники

- [Модель зрелости AI PDLC](ai-pdlc-maturity.md).
- [AI-Disrupt PSLC](ai-disrupt-pslc.md).
- [Vibe PPM](vibe-ppm.md).
