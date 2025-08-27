# 🎬 Movie API with FastAPI
A clean FastAPI service for managing movies with CRUD endpoints, SQLAlchemy ORM, Alembic migrations, and Pydantic v2 schemas. Includes a small service/DAO layer, tests, and optional Streamlit UI.

🧰 Tech Stack

Language: Python 3.9+

Web Framework: FastAPI (Starlette under the hood)

Data Validation: Pydantic v2

ORM: SQLAlchemy 2.x

Migrations: Alembic

ASGI Server: Uvicorn

DB: SQLite (default, for local & tests) / Postgres (optional, via psycopg[binary])

Testing: pytest, httpx test client

Config: pydantic-settings + .env

📁 Project Structure (key files)
movie-api-fastapi/
├─ app/
│  ├─ main.py                # FastAPI app entrypoint (includes health & router)
│  ├─ db.py                  # Session/engine & Base
│  ├─ models.py              # SQLAlchemy models (Movie)
│  ├─ schemas.py             # Pydantic models (MovieCreate/Update/Out)
│  ├─ routers/
│  │  └─ movies.py           # /movies CRUD endpoints
│  ├─ services/
│  │  └─ movie_service.py    # Business logic
│  ├─ dao/
│  │  └─ movie_dao.py        # DB access
│  └─ core/
│     └─ config.py           # Settings via pydantic-settings
├─ alembic/                  # Migration env & versions/
├─ alembic.ini
├─ requirements.txt
├─ pytest.ini
├─ tests/
│  ├─ test_api.py
│  ├─ test_movies.py
│  └─ test_service.py
└─ README.md

⚙️ Prerequisites

Python 3.9+ (project created/tested with 3.9; 3.10–3.12 also fine)

Virtual environment tool (e.g., python -m venv .venv)

SQLite ships with Python (default).
For Postgres, install psycopg[binary] and have a live DB URL.

🔐 Configuration

Configuration is managed via environment variables / .env file read by pydantic-settings.

Create a .env at the project root:

# SQLite (default, simple)
DATABASE_URL=sqlite:///./movies.db

# Optional: Postgres (example)
# DATABASE_URL=postgresql+psycopg://postgres:password@localhost:5432/movies

# SQLAlchemy echo logs (True/False)
SQLALCHEMY_ECHO=False


If you switch to Postgres, ensure pip install "psycopg[binary]" in your venv and that your DB exists.

🚀 Run the Project (Development)

Create & activate venv

python -m venv .venv
source .venv/bin/activate  # on macOS/Linux
# .venv\Scripts\activate   # on Windows PowerShell


Install dependencies

pip install -r requirements.txt


(First time) create DB schema
If you’re using SQLite and want to use migrations:

alembic upgrade head


If you haven’t generated a migration yet (fresh repo clone), run:

alembic revision --autogenerate -m "init movies"
alembic upgrade head


Start the API

uvicorn app.main:app --reload


Open the API docs:

Swagger UI: http://127.0.0.1:8000/docs

ReDoc: http://127.0.0.1:8000/redoc

Health check: http://127.0.0.1:8000/health

🧪 Run Tests

From the repo root (with venv active):

pytest -q          # quiet
# or
pytest -v          # verbose


Tests use the SQLite configuration by default and create an in-memory / temporary DB where applicable.

📚 API Overview

Health

GET /health → { "status": "ok" }

Movies

GET /movies/?limit=50&offset=0 – list movies (paginated)

POST /movies/ – create a movie
Request body:

{
  "title": "Inception",
  "description": "A mind-bending heist.",
  "year": 2010
}


GET /movies/{id} – get by id

PUT /movies/{id} – update (partial or full via schema)

DELETE /movies/{id} – delete by id

Open Swagger UI to try them interactively:
http://127.0.0.1:8000/docs

🗄️ Database & Migrations

Generate a migration

alembic revision --autogenerate -m "create movies table"


Apply migrations

alembic upgrade head


Downgrade example

alembic downgrade -1


Alembic reads DB URL from your settings (ultimately from .env).
If Alembic can’t find a URL, check alembic/env.py and app/core/config.py.

🛰️ Switching to Postgres

Install driver:

pip install "psycopg[binary]"


Update .env:

DATABASE_URL=postgresql+psycopg://USER:PASSWORD@HOST:PORT/DBNAME


Apply schema:

alembic upgrade head


Run:

uvicorn app.main:app --host 0.0.0.0 --port 8000

🌐 Swagger (OpenAPI) Link

Local (dev): http://127.0.0.1:8000/docs

Deployed: https://<your-domain-or-render-app>/docs

If you deploy on Render/Railway/Fly, set environment variables (e.g., DATABASE_URL) in the platform settings and start with:

uvicorn app.main:app --host 0.0.0.0 --port $PORT


✅ Troubleshooting

ModuleNotFoundError: app.* in tests: Ensure you run pytest from the repo root so Python sees the app package.

Pydantic v2 warnings: Use ConfigDict(from_attributes=True) in your Pydantic models instead of orm_mode=True.

Alembic KeyError 'url': Ensure your Alembic env reads the DB URL from settings and your .env is present.

Postgres driver errors: Install psycopg[binary] (not psycopg2) and verify your DATABASE_URL
