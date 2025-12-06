# FastAPI Calculation App

## What it does
- User registration (`POST /users/register`)
- User login (`POST /users/login`) → returns JWT access token
- Calculation BREAD endpoints (`/calculations`) — create/read/update/delete
- Swagger UI at `/docs`

## Run locally with Docker Compose
1. `docker compose up --build`
2. Open `http://localhost:8000/docs` to manually test.

## Run locally without Docker
1. Create a Postgres DB and export env var:
2. Install deps: `pip install -r requirements.txt`
3. Run: `uvicorn app.main:app --reload`

## Run tests locally
1. Make sure a Postgres test database exists (name `fastapi_test_db` or set `TEST_DATABASE_URL`):
2. Create the test DB and run `pytest -q`

## CI/CD
- GitHub Actions will start Postgres service in the workflow, run `pytest`, then on success build & push Docker image using secrets:
- `DOCKERHUB_USERNAME`
- `DOCKERHUB_TOKEN`
- `SECRET_KEY`

## Reflection (short)
- Implemented token-based login to secure create/edit/delete operations.
- Used SQLAlchemy sync API for simplicity in tests.
- Tests are integration tests hitting the FastAPI TestClient and a real Postgres instance in CI.
