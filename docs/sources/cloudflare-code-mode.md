# Code Mode: The better way to use MCP

Инженерная статья Cloudflare от 26 сентября 2025 года. [Оригинал](https://blog.cloudflare.com/code-mode/).

Cloudflare превращает схемы инструментов MCP в описания TypeScript. Модель пишет код, который связывает вызовы и отбирает данные для итогового ответа. Исполнение вынесено в изолят V8. Родительская среда предоставляет разрешённые интерфейсы и выполняет авторизованные обращения к MCP.

| Компонент | Роль | Что внесено |
|---|---|---|
| Code Mode | Композиция вызовов в скрипте | Дополнена [карточка практики](../../solutions/practices/tool-code-mode/README.md). Связаны варианты с готовым скриптом Uber и кодом, который пишет модель |
| Agents SDK и адаптер для AI SDK | Преобразование схем и предоставление инструмента исполнения | Добавлена [карточка пакета Cloudflare Code Mode](../../solutions/frameworks/cloudflare-codemode/README.md). Хост и AI SDK учтены как контекст интеграции |
| Worker Loader, V8, Wrangler и workerd | Динамический запуск изолятов и локальная разработка | Добавлена [карточка Dynamic Workers](../../solutions/tools/cloudflare-dynamic-workers/README.md). V8, Wrangler и workerd описаны как части среды |
| MCP и RPC-привязки | Описание инструментов и вызовы через родительскую среду | [MCP уже в каталоге](../../solutions/frameworks/model-context-protocol/README.md). [GitMCP](../../solutions/tools/gitmcp/README.md) в статье служит демонстрационным сервером |

В статье весь интерфейс загружался заранее, а Worker Loader был в закрытой бете для production. В актуальной документации пакета описаны поиск и запрос схем по необходимости. Для размещённого исполнения Cloudflare публикует отдельную тарификацию. [Устройство пакета](https://developers.cloudflare.com/agents/tools/codemode/how-it-works/) · [Тарифы](https://developers.cloudflare.com/dynamic-workers/pricing/).

Выводы статьи о качестве и экономии относятся к наблюдениям Cloudflare. Результат зависит от числа шагов, размера возвращаемых данных и стоимости исполнения. Ограничения изолята проверяются вместе с правами и поведением подключённых инструментов. Собственных прогонов пока нет.
