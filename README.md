# Tsyganestan · Travel Marketplace Demo

**Русский** · [English](README.en.md)

Шуточный прототип маркетплейса путешествий, сделанный для чемпионата. В основе — каталог авиабилетов и туров, пользовательские и бизнес-сценарии. Клиент на React Native, сервер на FastAPI.

[Открыть веб-демо](https://kleshny77.github.io/Tsyganestan/) · [Концепция проекта](CONCEPT.md)

Веб-демо работает с тестовыми данными. Оно показывает интерфейс и основные переходы.

## Запуск

### Бекенд (FastAPI, порт 8000)

```bash
# Локально через SQLite
pip install -r requirements-local.txt
APP_ENV=development uvicorn app.main:app --reload

# Через Docker Compose (Postgres)
make run-local
```

Документация API: http://localhost:8000/docs

Для развёртывания задайте уникальный `SECRET_KEY` длиной от 32 байт через окружение. В режиме разработки при пустой настройке ключ генерируется на время работы процесса. Для выпусков Android используйте собственную release-подпись. GitHub Actions собирает APK для отладки.

Самостоятельная регистрация доступна для пользователя и турагента. Роль администратора назначается отдельно.

### Фронтенд (React Native Web, порт 8081)

```bash
cd front
npm ci --legacy-peer-deps --ignore-scripts
npm run web
```

Откройте http://localhost:8081

Фронтенд проксирует запросы к `/auth`, `/tours`, `/users` на `http://localhost:8000` через webpack dev server proxy. Убедитесь, что бекенд запущен перед стартом фронтенда.
