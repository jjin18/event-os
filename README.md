# Event OS (scaffold)

PRD-aligned stack: **React/Vite** (`apps/web`), **FastAPI** (`apps/api`), **LangGraph** stub (`app/agents/ops_graph.py`), **PostgreSQL + pgvector** (Docker locally, Railway in prod).

## Prerequisites

- Node 20+ and npm
- Python 3.11+
- Docker Desktop (optional, for local Postgres)

## Local database (pgvector)

From repo root:

```powershell
docker compose up -d
```

This starts Postgres 16 with the `pgvector` image on port `5432`.

Copy env template:

```powershell
Copy-Item .env.example apps\api\.env
```

Default `DATABASE_URL` in `.env.example` matches Docker. For **Railway**: create a Postgres plugin, enable the **pgvector** extension in a migration or SQL console (`CREATE EXTENSION IF NOT EXISTS vector;`), then set `DATABASE_URL` in `apps/api/.env` to the connection string Railway provides. Use the **async** form the API expects:

`postgresql+asyncpg://USER:PASSWORD@HOST:PORT/DATABASE`

If Railway gives `postgresql://` only, swap the scheme to `postgresql+asyncpg`.

## API

```powershell
cd apps\api
python -m venv .venv
.\.venv\Scripts\pip install -e .
.\.venv\Scripts\uvicorn app.main:app --reload --host 127.0.0.1 --port 8010
```

If `8010` is free, open [http://127.0.0.1:8010/docs](http://127.0.0.1:8010/docs). Health: `GET /health`, DB: `GET /health/db` (needs Postgres up).

The Vite app proxies `/api/*` to `8010` (see `apps/web/vite.config.ts`). Change the port there if you prefer another.

## Web

```powershell
cd apps\web
npm install
npm run dev
```

Open [http://localhost:5173](http://localhost:5173). The stub UI calls `POST /api/agents/ops/plan`.

## Integrations (keys in `apps/api/.env`)

| Service    | Notes |
|-----------|--------|
| Proxycurl | Nubela LinkedIn API; set `PROXYCURL_API_KEY`. |
| GitHub    | Fine-grained or classic PAT with read-only public data; `GITHUB_TOKEN`. |
| Apollo    | `APOLLO_API_KEY` — follow Apollo’s current REST API for people search/enrich. |
| Luma      | API key for your org’s events (check Luma developer docs). |
| Clay      | Workspace API key; use for outbound sync. |
| HubSpot   | Private app access token. |
| Airtable  | PAT + base ID for your base. |
| Gmail     | Google Cloud OAuth (installed app or workspace) — store refresh token server-side only. |

Skeleton HTTP helpers live in `app/integrations/placeholders.py` (expand with real clients).

## Alembic

```powershell
cd apps\api
.\.venv\Scripts\alembic revision --autogenerate -m "init"
.\.venv\Scripts\alembic upgrade head
```

Add SQLAlchemy models under `app/db` and wire `target_metadata` in `alembic/env.py` when you introduce models.
