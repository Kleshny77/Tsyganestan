# Tsyganestan · Travel Marketplace Demo

**Русский** · [English](README.en.md)

Шуточный прототип маркетплейса путешествий, сделанный для чемпионата. В основе — каталог авиабилетов и туров, пользовательские и бизнес-сценарии. Клиент на React Native, сервер на FastAPI.

[Открыть веб-демо](https://kleshny77.github.io/Tsyganestan/) · [Концепция проекта](CONCEPT.md)

Веб-демо работает с тестовыми данными. Оно показывает интерфейс и основные переходы.

## Запуск

### Бекенд (FastAPI, порт 8000)

```bash
# Локально через SQLite
pip install -r requirements.txt
uvicorn app.main:app --reload

# Через Docker Compose (Postgres)
make run-local
```

Документация API: http://localhost:8000/docs

### Фронтенд (React Native Web, порт 8081)

```bash
cd front
yarn install
yarn web
```

Откройте http://localhost:8081

Фронтенд проксирует запросы к `/auth`, `/tours`, `/users` на `http://localhost:8000` через webpack dev server proxy. Убедитесь, что бекенд запущен перед стартом фронтенда.
