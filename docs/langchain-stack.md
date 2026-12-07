# Стек LangChain и альтернативы

Состав сверён 26 ноября 2026 года по оглавлению и индексу документации.
7 декабря 2026 года повторно сверена [главная страница документации](https://docs.langchain.com/):
три группы Agent Runtime, Agent Improvement и Agent Governance по-прежнему
покрыты существующими карточками. Сведения отдельных продуктов и исторические
счётчики популярности ниже при этой сверке не обновлялись. Открытые SDK и
коммерческие услуги LangSmith рассматриваются раздельно.
Python и JavaScript представлены общей карточкой соответствующего проекта.
У Agent Server, Studio и Sandboxes отдельные карточки. Варианты размещения,
учётные записи и общие политики платформы описаны в карточке LangSmith.
[Документация LangChain](https://docs.langchain.com/), [индекс документации](https://docs.langchain.com/llms.txt).

[LangChain](../solutions/frameworks/langchain/README.md) даёт готовый
цикл агента поверх [LangGraph](../solutions/orchestration/langgraph/README.md).
[Deep Agents](../solutions/frameworks/deepagents/README.md) добавляет
планирование, подагентов и файловый контекст. [Managed Deep Agents](../solutions/orchestration/managed-deep-agents/README.md)
управляет этим циклом на [Agent Server](../solutions/orchestration/langsmith-agent-server/README.md).
[LangSmith](../solutions/tools/langsmith/README.md) может принимать трассы
агентов из других фреймворков и сред размещения.
[Build](https://docs.langchain.com/build-overview), [Deploy](https://docs.langchain.com/langsmith/deploy-overview),
[Observability](https://docs.langchain.com/langsmith/observability).

При сравнении фиксируем задачу и ожидаемый результат. Для SDK полезно
сохранять одну модель и одинаковые инструменты. Для услуг размещения
сравниваем жизненный цикл сессии, сетевые границы и полную стоимость.
Для оценки и наблюдаемости используем один датасет и одинаковые трассы.

## Карта замен

В каждой карточке указано, какую часть сценария покрывает альтернатива.
Порядок в строке отражает близость назначения, а перечень звёзд ниже
показывает только публичный интерес к репозиториям.

### Agent Runtime

| Компонент | Назначение | Основные альтернативы |
|---|---|---|
| [LangSmith Fleet](../solutions/orchestration/langsmith-fleet/README.md) | Конструктор и среда запуска агентов без кода с шаблонами, подключениями и расписаниями. | [Microsoft Copilot Studio](../solutions/orchestration/copilot-studio/README.md), [Dify](../solutions/orchestration/dify/README.md), [Langflow](../solutions/orchestration/langflow/README.md), [n8n](../solutions/orchestration/n8n/README.md) |
| [Managed Deep Agents](../solutions/orchestration/managed-deep-agents/README.md) | Управляемый Deep Agents harness с инструментами, памятью, каналами и расписаниями. | [Amazon Bedrock AgentCore](../solutions/orchestration/bedrock-agentcore/README.md), [Microsoft Foundry Agent Service](../solutions/orchestration/foundry-agent-service/README.md), [Google Cloud Agent Runtime](../solutions/orchestration/google-agent-runtime/README.md), [Deep Agents](../solutions/frameworks/deepagents/README.md) |
| [Deep Agents](../solutions/frameworks/deepagents/README.md) | Готовые механизмы планирования, подагентов, файлового контекста и работы с длинными задачами. | [Claude Agent SDK](../solutions/frameworks/claude-agent-sdk/README.md), [OpenAI Agents SDK](../solutions/frameworks/openai-agents-sdk/README.md), [CrewAI](../solutions/orchestration/crewai/README.md), [Google Agent Development Kit](../solutions/frameworks/google-adk/README.md) |
| [LangChain](../solutions/frameworks/langchain/README.md) | SDK для сборки агентов из модели, инструментов и middleware поверх LangGraph. | [OpenAI Agents SDK](../solutions/frameworks/openai-agents-sdk/README.md), [Pydantic AI](../solutions/frameworks/pydantic-ai/README.md), [LlamaIndex](../solutions/frameworks/llamaindex/README.md), [Haystack](../solutions/frameworks/haystack/README.md), [Google Agent Development Kit](../solutions/frameworks/google-adk/README.md) |
| [LangGraph](../solutions/orchestration/langgraph/README.md) | Графы с явными переходами, состоянием, прерыванием и продолжением. | [Google Agent Development Kit](../solutions/frameworks/google-adk/README.md), [CrewAI](../solutions/orchestration/crewai/README.md), [Temporal](../solutions/orchestration/temporal/README.md) |
| [OpenWiki](../solutions/asdlc/openwiki/README.md) | CLI LangChain для генерации и обновления Markdown-вики, которую используют coding-агенты. | [DeepWiki-Open](../solutions/asdlc/deepwiki-open/README.md), [DeepWiki](../solutions/asdlc/deepwiki/README.md), [Git](../solutions/tools/git/README.md) |
| [LangSmith Studio](../solutions/tools/langsmith-studio/README.md) | Среда интерактивного запуска и отладки агентов через протокол Agent Server. | [Google Agent Development Kit](../solutions/frameworks/google-adk/README.md), [Langflow](../solutions/orchestration/langflow/README.md), [Arize Phoenix](../solutions/tools/phoenix/README.md) |
| [LangSmith Agent Server](../solutions/orchestration/langsmith-agent-server/README.md) | Runtime развёртывания агентов с API для потоков и запусков, persistence и streaming. | [Amazon Bedrock AgentCore](../solutions/orchestration/bedrock-agentcore/README.md), [Google Cloud Agent Runtime](../solutions/orchestration/google-agent-runtime/README.md), [Microsoft Foundry Agent Service](../solutions/orchestration/foundry-agent-service/README.md), [Temporal](../solutions/orchestration/temporal/README.md) |
| [LangSmith Sandboxes](../solutions/tools/langsmith-sandboxes/README.md) | Управляемые изолированные среды для команд, файлов и исполнения кода агентами. | [E2B](../solutions/tools/e2b/README.md), [Daytona](../solutions/tools/daytona/README.md), [Amazon Bedrock AgentCore](../solutions/orchestration/bedrock-agentcore/README.md) |

### Agent Improvement

| Компонент | Назначение | Основные альтернативы |
|---|---|---|
| [LangSmith Evaluation](../solutions/asdlc/langsmith-evaluation/README.md) | Наборы данных, оценщики и эксперименты для сравнения версий агента и анализа рабочих запусков. | [Braintrust](../solutions/tools/braintrust/README.md), [promptfoo](../solutions/asdlc/promptfoo/README.md), [Arize Phoenix](../solutions/tools/phoenix/README.md), [Langfuse](../solutions/tools/langfuse/README.md), [Inspect AI](../solutions/asdlc/inspect-ai/README.md) |
| [LangSmith Observability](../solutions/tools/langsmith-observability/README.md) | Трассировка шагов агента, мониторинг задержек, ошибок и затрат в LangSmith. | [Langfuse](../solutions/tools/langfuse/README.md), [Arize Phoenix](../solutions/tools/phoenix/README.md), [Datadog Agent Observability](../solutions/tools/datadog-agent-observability/README.md), [Braintrust](../solutions/tools/braintrust/README.md) |
| [LangSmith Engine](../solutions/asdlc/langsmith-engine/README.md) | Агент анализа трасс, который группирует проблемы и предлагает исправления и наборы проверок. | [Braintrust](../solutions/tools/braintrust/README.md), [Datadog Agent Observability](../solutions/tools/datadog-agent-observability/README.md), [Langfuse](../solutions/tools/langfuse/README.md) |

### Agent Governance

| Компонент | Назначение | Основные альтернативы |
|---|---|---|
| [LangSmith](../solutions/tools/langsmith/README.md) | Платформа LangChain для трассировки, оценки, развёртывания и управления агентами. | [Langfuse](../solutions/tools/langfuse/README.md), [Arize Phoenix](../solutions/tools/phoenix/README.md), [Braintrust](../solutions/tools/braintrust/README.md), [Datadog Agent Observability](../solutions/tools/datadog-agent-observability/README.md) |
| [LangSmith LLM Gateway](../solutions/tools/langsmith-llm-gateway/README.md) | Шлюз вызовов моделей с маршрутизацией, политиками и трассировкой в LangSmith. | [LiteLLM](../solutions/frameworks/litellm/README.md), [Portkey AI Gateway](../solutions/tools/portkey/README.md), [Kong AI Gateway](../solutions/tools/kong-ai-gateway/README.md), [OpenRouter](../solutions/frameworks/openrouter/README.md), [Langfuse](../solutions/tools/langfuse/README.md) |
| [LangSmith Tool Gateway](../solutions/tools/langsmith-tool-gateway/README.md) | Управляемая точка доступа к инструментам MCP с учётными данными, политиками и аудитом. | [Docker MCP Gateway](../solutions/tools/docker-mcp-gateway/README.md), [Amazon Bedrock AgentCore](../solutions/orchestration/bedrock-agentcore/README.md), [Kong AI Gateway](../solutions/tools/kong-ai-gateway/README.md), [Microsoft Foundry Agent Service](../solutions/orchestration/foundry-agent-service/README.md) |
| [LangSmith Agent Registry](../solutions/tools/langsmith-agent-registry/README.md) | Реестр агентов и их окружений, связывающий трассы, оценки, развёртывания и оповещения. | [Google Cloud Agent Registry](../solutions/tools/google-agent-registry/README.md), [Backstage](../solutions/tools/backstage/README.md), [Microsoft Foundry Control Plane](../solutions/tools/foundry-control-plane/README.md) |

## Публичные признаки распространённости

Для открытых репозиториев использованы счётчики GitHub API на дату сверки.
Stars — мера интереса к репозиторию. По ним нельзя определить количество
активных установок. Для Kong, n8n и других платформ счётчик относится ко всему
репозиторию, а не к отдельной агентной функции. Числа округлены до сотен.

| Решение | GitHub stars | Репозиторий |
|---|---:|---|
| [n8n](../solutions/orchestration/n8n/README.md) | 212 300 | [GitHub](https://github.com/n8n-io/n8n) |
| [Dify](../solutions/orchestration/dify/README.md) | 162 000 | [GitHub](https://github.com/langgenius/dify) |
| [Langflow](../solutions/orchestration/langflow/README.md) | 157 000 | [GitHub](https://github.com/langflow-ai/langflow) |
| [LangChain](../solutions/frameworks/langchain/README.md) | 150 000 | [GitHub](https://github.com/langchain-ai/langchain) |
| [LiteLLM](../solutions/frameworks/litellm/README.md) | 64 000 | [GitHub](https://github.com/BerriAI/litellm) |
| [CrewAI](../solutions/orchestration/crewai/README.md) | 61 300 | [GitHub](https://github.com/crewAIInc/crewAI) |
| [LlamaIndex](../solutions/frameworks/llamaindex/README.md) | 53 000 | [GitHub](https://github.com/run-llama/llama_index) |
| [LangGraph](../solutions/orchestration/langgraph/README.md) | 45 500 | [GitHub](https://github.com/langchain-ai/langgraph) |
| [Kong AI Gateway](../solutions/tools/kong-ai-gateway/README.md) | 44 400 | [GitHub](https://github.com/Kong/kong) |
| [Langfuse](../solutions/tools/langfuse/README.md) | 37 900 | [GitHub](https://github.com/langfuse/langfuse) |
| [Backstage](../solutions/tools/backstage/README.md) | 34 900 | [GitHub](https://github.com/backstage/backstage) |
| [Deep Agents](../solutions/frameworks/deepagents/README.md) | 31 600 | [GitHub](https://github.com/langchain-ai/deepagents) |
| [OpenAI Agents SDK](../solutions/frameworks/openai-agents-sdk/README.md) | 30 900 | [GitHub](https://github.com/openai/openai-agents-python) |
| [promptfoo](../solutions/asdlc/promptfoo/README.md) | 27 700 | [GitHub](https://github.com/promptfoo/promptfoo) |
| [Haystack](../solutions/frameworks/haystack/README.md) | 27 100 | [GitHub](https://github.com/deepset-ai/haystack) |
| [Temporal](../solutions/orchestration/temporal/README.md) | 24 600 | [GitHub](https://github.com/temporalio/temporal) |
| [Google Agent Development Kit](../solutions/frameworks/google-adk/README.md) | 22 400 | [GitHub](https://github.com/google/adk-python) |
| [Pydantic AI](../solutions/frameworks/pydantic-ai/README.md) | 21 400 | [GitHub](https://github.com/pydantic/pydantic-ai) |
| [DeepWiki-Open](../solutions/asdlc/deepwiki-open/README.md) | 18 500 | [GitHub](https://github.com/AsyncFuncAI/deepwiki-open) |
| [OpenWiki](../solutions/asdlc/openwiki/README.md) | 18 100 | [GitHub](https://github.com/langchain-ai/openwiki) |
| [E2B](../solutions/tools/e2b/README.md) | 15 000 | [GitHub](https://github.com/e2b-dev/E2B) |
| [Portkey AI Gateway](../solutions/tools/portkey/README.md) | 13 500 | [GitHub](https://github.com/Portkey-AI/gateway) |
| [Arize Phoenix](../solutions/tools/phoenix/README.md) | 12 400 | [GitHub](https://github.com/Arize-ai/phoenix) |
| [Claude Agent SDK](../solutions/frameworks/claude-agent-sdk/README.md) | 8 600 | [GitHub](https://github.com/anthropics/claude-agent-sdk-python) |
| [Docker MCP Gateway](../solutions/tools/docker-mcp-gateway/README.md) | 1 600 | [GitHub](https://github.com/docker/mcp-gateway) |

Для пакетов, доступных через npm, есть также сравнимый недавний сигнал.
Ниже скачивания за 30 дней, с 27 октября по 25 ноября 2026 года.
Счётчик включает CI, повторные установки и транзитивные зависимости.
Установка через Docker или Python, а также использование облачного сервиса
в этот счётчик не попадают.

| Пакет | Скачивания | Источник |
|---|---:|---|
| `@langchain/langgraph` | 21 581 991 | [npm API](https://api.npmjs.org/downloads/point/2026-10-27:2026-11-25/@langchain/langgraph) |
| `langchain` | 17 623 817 | [npm API](https://api.npmjs.org/downloads/point/2026-10-27:2026-11-25/langchain) |
| `@openai/agents` | 10 426 282 | [npm API](https://api.npmjs.org/downloads/point/2026-10-27:2026-11-25/@openai/agents) |
| `promptfoo` | 5 345 791 | [npm API](https://api.npmjs.org/downloads/point/2026-10-27:2026-11-25/promptfoo) |
| `deepagents` | 2 712 056 | [npm API](https://api.npmjs.org/downloads/point/2026-10-27:2026-11-25/deepagents) |
| `n8n` | 525 937 | [npm API](https://api.npmjs.org/downloads/point/2026-10-27:2026-11-25/n8n) |
| `openwiki` | 336 810 | [npm API](https://api.npmjs.org/downloads/point/2026-10-27:2026-11-25/openwiki) |

Для коммерческих продуктов доступны отдельные публичные внедрения и материалы
поставщиков. У них нет общего знаменателя, поэтому численного рейтинга
облачных сервисов здесь нет.

- Amazon Bedrock AgentCore, Microsoft Foundry Agent Service и Copilot Studio имеют опубликованные примеры использования. [AWS](https://aws.amazon.com/solutions/case-studies/cox-auto-case-study/), [Microsoft Foundry](https://www.microsoft.com/en/customers/story/27624-armanino-advisory-microsoft-foundry), [Copilot Studio](https://www.microsoft.com/en/customers/story/26197-regal-rexnord-microsoft-copilot-studio/).
- У Braintrust и Datadog опубликованы кейсы трассировки и оценки приложений. [Braintrust](https://www.braintrust.dev/customers), [Datadog](https://www.datadoghq.com/case-studies/fintool/).
- Для Google Agent Runtime, Google Agent Registry и Foundry Control Plane актуальная документация подтверждает сопоставимость по функциям. Публичный сопоставимый счётчик использования этих компонентов в обзоре отсутствует. [Agent Runtime](https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime), [Google Agent Registry](https://docs.cloud.google.com/agent-registry/overview), [Foundry Control Plane](https://learn.microsoft.com/en-us/azure/foundry/control-plane/overview).
- Счётчик исторического репозитория Daytona исключён из таблицы. Репозиторий архивирован, а текущий runtime поставщик перевёл на закрытую модель. [Объявление Daytona](https://www.daytona.io/dotfiles/updates/daytona-is-going-closed-source), [архив](https://github.com/daytonaio/daytona).
- DeepWiki — размещённый у Cognition сервис документации по репозиториям. Открытый каталог подтверждает доступность веб-вики. Самостоятельное размещение покрывает независимый DeepWiki-Open. [DeepWiki](https://deepwiki.com/), [DeepWiki-Open](https://github.com/AsyncFuncAI/deepwiki-open).

Все новые решения имеют статус `candidate`. Критерии в ADR описывают будущие
пилоты. Результатов собственных прогонов пока нет.
