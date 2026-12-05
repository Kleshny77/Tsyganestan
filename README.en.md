# Tsyganestan · Travel Marketplace Demo

[Русский](README.md) · **English**

A tongue-in-cheek travel marketplace prototype built for a competition. It brings together a catalog of flights and tours and workflows for customers and businesses. The client uses React Native and the server uses FastAPI.

[Open the web demo](https://kleshny77.github.io/Tsyganestan/) · [Project concept](CONCEPT.md)

The web demo runs on test data. It showcases the interface and the main navigation flows.

## Run locally

### Backend on FastAPI, port 8000

```bash
# Locally with SQLite
pip install -r requirements-local.txt
APP_ENV=development uvicorn app.main:app --reload

# With Docker Compose and Postgres
make run-local
```

The API documentation is at http://localhost:8000/docs.

Set a unique `SECRET_KEY` of at least 32 bytes in the deployment environment. Development generates a per-process key if the setting is empty. Sign Android releases with a separate release key. GitHub Actions builds a debug APK.

Self-registration is available to users and tour agents. Administrators are provisioned separately.

### Frontend on React Native Web, port 8081

```bash
cd front
npm ci --legacy-peer-deps --ignore-scripts
npm run web
```

Open http://localhost:8081.

The frontend uses the webpack development-server proxy to forward requests to `/auth`, `/tours`, and `/users` to `http://localhost:8000`. Start the backend before launching the frontend.
