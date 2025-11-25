# Smart Expense Tracker — Demo

## Prereqs

- Python 3.9+
- Node (for frontend) or Yarn
- Docker (to run Postgres) or a running Postgres instance

## Quick start (local)

1. Start Postgres:
cd infra
docker compose up -d

2. Backend:
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
optionally edit .env
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

3. Frontend:
cd frontend
npm install
npm start


4. Demo flow:
- Import CSV: `POST /api/expenses/import-csv` (use Browser/Insomnia/Postman).
- Generate forecast: `POST http://localhost:8000/api/forecasts/generate/1`
- Open frontend at `http://localhost:3000`

## Notes
- This scaffold uses local sentence-transformers for classification and Prophet for forecasting.
- Tip-generation using an LLM is not included in this minimal scaffold — I can add a local LLM integration (Ollama / HF) next.

# Docker command
- docker exec -it infra-db-1 psql -U dev -d expenses
- \dt