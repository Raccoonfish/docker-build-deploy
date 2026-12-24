# docker-build-deploy

Python-приложение с мониторингом и алертами в Telegram.


## Стек
- **VictoriaMetrics**: сбор и хранение метрик
- **Node Exporter**: метрики хоста
- **vmalert**: проверка правил алертов
- **Alertmanager**: уведомления в Telegram
- **Grafana**: дашборды

## Запуск
Для работы требуются Linux, Docker Compose и прокси на `127.0.0.1:2080` с доступом к `api.telegram.org`.

cp monitoring/alertmanager/config.example.yml monitoring/alertmanager/config.yml
cp compose/.env.example compose/.env
# затем впишите свои значения

1. Укажите `bot_token` и `chat_id` в `monitoring/alertmanager/config.yml`
2. Из корня проекта выполните

```bash
docker compose -f compose/docker-compose.yml up -d --build
```

## Адреса
|Сервис|URL|
|---|---|
|Python app|http://localhost:7000|
|Grafana|http://localhost:3000|
|VictoriaMetrics|http://localhost:8428|
|Alertmanager|http://localhost:9093|

## Структура

````text
.
├── compose/
├── monitoring/
│   ├── alertmanager/
│   ├── grafana/
│   │   └── provisioning/
│   │       ├── dashboards/
│   │       └── datasources/
│   └── victoriametrics/
│       ├── alert.rules
│       └── scrape.yml
├── src/
│   └── python/
└── README.md
```