# Treasury Liquidity Stress Intelligence (TLSI)

TLSI is a full-stack treasury risk platform with a FastAPI backend and React frontend for liquidity forecasting, stress simulation, and anomaly monitoring.

## Tech Stack
- **Frontend:** React + TypeScript + Vite
- **Backend:** FastAPI + SQLAlchemy
- **Database:** PostgreSQL (Docker) / SQLite (default local fallback)
- **ML Service Layer:** Forecast, stress, and anomaly adapters with model registry fallback
- **DevOps:** Docker Compose + GitHub Actions CI

## Monorepo Structure
- `/frontend` - React dashboard (forecast, stress, anomaly pages)
- `/backend` - FastAPI API, services, models, migrations, tests
- `/data` - Data artifacts and synthetic dataset placeholders
- `/infra` - Release checklist and rollback procedures
- `/.github/workflows` - CI pipeline

## API Contracts
All APIs are versioned under `/api/v1`.

- `GET /health` - service health
- `GET /metrics` - request counters
- `GET /forecast?horizon_days=7` - liquidity forecast response
- `POST /stress/simulate` - stress simulation by scenario
- `GET /anomalies?limit=10` - anomaly list

Role header:
- `X-Role: analyst` for forecast and anomaly endpoints
- `X-Role: admin` for stress simulation endpoint

## Local Development

### Option A: Docker Compose
```bash
docker-compose up --build
```
- Frontend: `http://localhost:4173`
- Backend: `http://localhost:8000`

### Option B: Run Services Separately
Backend:
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Frontend:
```bash
cd frontend
npm install
npm run dev
```

## Environment Strategy
Environment templates are provided at repository root:
- `.env.dev`
- `.env.stage`
- `.env.prod`

Backend-specific defaults are in `backend/.env.example`.

## Database and Migrations
- SQLAlchemy models are auto-created at startup for local development.
- Baseline SQL schema is in `backend/migrations/001_init.sql`.

## Testing and Quality
Backend:
```bash
cd backend
ruff check app tests
pytest
```

Frontend:
```bash
cd frontend
npm run lint
npm run test
npm run build
```

## CI/CD
GitHub Actions workflow (`.github/workflows/ci.yml`) runs:
- Backend lint + tests
- Frontend lint + tests + build

## Release Safety
- Release checklist: `infra/release-checklist.md`
- Rollback playbook: `infra/rollback-procedure.md`
