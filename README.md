# Kubernetes Voting App

A simple microservices-based voting application designed as a DevOps/Kubernetes learning project.

## 1. What the application does

The application lets a user:

- View three candidates.
- Select a candidate.
- Cast a vote.
- See updated vote totals.

The frontend is React + Vite. Two small FastAPI services handle voting and results. Both services use the same PostgreSQL database.

## 2. Architecture

```text
                    +------------------+
                    |     Frontend     |
                    | React + Vite     |
                    +--------+---------+
                             |
                 +-----------+-----------+
                 |                       |
                 v                       v
        +----------------+      +----------------+
        | Voting Service |      | Results Service|
        |   FastAPI      |      |    FastAPI     |
        +-------+--------+      +--------+-------+
                |                        |
                +-----------+------------+
                            |
                            v
                    +---------------+
                    |  PostgreSQL   |
                    +---------------+
```

The voting service writes votes. The results service reads votes and calculates totals.

For Docker Compose, the Vite development server proxies `/api/voting` to the `voting-service` container and `/api/results` to the `results-service` container. This lets containers communicate using Docker service names.

## 3. Folder structure

```text
voting-app/
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── App.css
│   │   └── main.jsx
│   ├── Dockerfile
│   ├── index.html
│   ├── package.json
│   └── vite.config.js
├── voting-service/
│   ├── app/
│   │   ├── routes/
│   │   │   └── voting.py
│   │   ├── database.py
│   │   ├── main.py
│   │   ├── models.py
│   │   └── schemas.py
│   ├── Dockerfile
│   └── requirements.txt
├── results-service/
│   ├── app/
│   │   ├── routes/
│   │   │   └── results.py
│   │   ├── database.py
│   │   ├── main.py
│   │   ├── models.py
│   │   └── schemas.py
│   ├── Dockerfile
│   └── requirements.txt
├── database/
│   └── init.sql
├── docker-compose.yml
└── .gitignore
```

## 4. Prerequisites

### Without Docker

Install:

- Python 3.11+
- Node.js 18+
- npm
- PostgreSQL 14+

### With Docker

Install:

- Docker
- Docker Compose

## 5. Run without Docker

### Start PostgreSQL

Create a database named `voting_db`, then run:

```bash
psql -U postgres -d voting_db -f database/init.sql
```

Set the database variables in your shell.

Linux/macOS:

```bash
export DATABASE_HOST=localhost
export DATABASE_PORT=5432
export DATABASE_NAME=voting_db
export DATABASE_USER=postgres
export DATABASE_PASSWORD=your_password
export FRONTEND_ORIGIN=http://localhost:5173
```

Windows PowerShell:

```powershell
$env:DATABASE_HOST="localhost"
$env:DATABASE_PORT="5432"
$env:DATABASE_NAME="voting_db"
$env:DATABASE_USER="postgres"
$env:DATABASE_PASSWORD="your_password"
$env:FRONTEND_ORIGIN="http://localhost:5173"
```

### Start the voting service

```bash
cd voting-service
python -m venv .venv
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Windows:

```powershell
.venv\Scripts\Activate.ps1
```

Install dependencies and start:

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8001
```

### Start the results service

Open another terminal:

```bash
cd results-service
python -m venv .venv
```

Activate the environment, then:

```bash
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8002
```

### Start the frontend

Open another terminal:

```bash
cd frontend
npm install
```

Create `frontend/.env`:

```env
VITE_VOTING_API_URL=http://localhost:8001
VITE_RESULTS_API_URL=http://localhost:8002
```

Then run:

```bash
npm run dev
```

Open the URL printed by Vite, normally `http://localhost:5173`.

## 6. Run with Docker Compose

From the project root:

```bash
docker compose up --build
```

Open:

```text
http://localhost:5173
```

The Compose services are:

| Service | URL / Port |
|---|---|
| Frontend | http://localhost:5173 |
| Voting Service | http://localhost:8001 |
| Results Service | http://localhost:8002 |
| PostgreSQL | localhost:5432 |

Inside the Compose network, services use these names:

- `voting-service`
- `results-service`
- `postgres`

The database is initialized automatically from `database/init.sql` on the first PostgreSQL startup.

To stop the application:

```bash
docker compose down
```

To stop it and delete the database volume:

```bash
docker compose down -v
```

## 7. Test each API

### Voting service health

```bash
curl http://localhost:8001/health
```

Expected:

```json
{"status":"healthy"}
```

### Results service health

```bash
curl http://localhost:8002/health
```

Expected:

```json
{"status":"healthy"}
```

### Get candidates

```bash
curl http://localhost:8001/candidates
```

Expected:

```json
[
  {"id":1,"name":"Candidate A"},
  {"id":2,"name":"Candidate B"},
  {"id":3,"name":"Candidate C"}
]
```

IDs can differ only if you changed the database.

### Cast a vote

```bash
curl -X POST http://localhost:8001/votes \
  -H "Content-Type: application/json" \
  -d '{"candidate_id":1}'
```

Expected:

```json
{"message":"Vote cast successfully"}
```

### Get results

```bash
curl http://localhost:8002/results
```

Example:

```json
[
  {"candidate_id":1,"candidate_name":"Candidate A","vote_count":1},
  {"candidate_id":2,"candidate_name":"Candidate B","vote_count":0},
  {"candidate_id":3,"candidate_name":"Candidate C","vote_count":0}
]
```

## 8. Example API requests

### Get candidates

```http
GET /candidates
```

### Vote

```http
POST /votes
Content-Type: application/json

{
  "candidate_id": 1
}
```

### Get results

```http
GET /results
```

### Health

```http
GET /health
```

## 9. Environment variables

### Backend services

Both backend services use:

| Variable | Example | Purpose |
|---|---|---|
| `DATABASE_HOST` | `localhost` or `postgres` | PostgreSQL hostname |
| `DATABASE_PORT` | `5432` | PostgreSQL port |
| `DATABASE_NAME` | `voting_db` | Database name |
| `DATABASE_USER` | `postgres` | Database user |
| `DATABASE_PASSWORD` | `your_password` | Database password |
| `FRONTEND_ORIGIN` | `http://localhost:5173` | Allowed browser origin for CORS |

No database credentials are stored in Python source code.

### Frontend

| Variable | Local value | Docker Compose value |
|---|---|---|
| `VITE_VOTING_API_URL` | `http://localhost:8001` | `/api/voting` |
| `VITE_RESULTS_API_URL` | `http://localhost:8002` | `/api/results` |

Vite exposes variables prefixed with `VITE_` to browser code, so do not put secrets in them.

## 10. Common troubleshooting

### Backend cannot connect to PostgreSQL

Check that PostgreSQL is running and that the database variables are correct.

With Compose:

```bash
docker compose ps
docker compose logs postgres
```

Remember that the backend uses `postgres` as the database hostname inside Compose, not `localhost`.

### Frontend cannot reach an API

Without Docker, confirm:

```text
Voting Service: http://localhost:8001
Results Service: http://localhost:8002
```

With Docker Compose, the frontend uses Vite's proxy:

```text
/api/voting  -> voting-service:8001
/api/results -> results-service:8002
```

### Database already has old data

Reset the Compose database:

```bash
docker compose down -v
docker compose up --build
```

### Port already in use

If ports 5173, 8001, 8002, or 5432 are already occupied, stop the process using the port or change the host-side port in `docker-compose.yml`.

## 11. Run the automated tests

Each service has an independent pytest suite. The tests use a fresh in-memory SQLite database and FastAPI dependency overrides; they do not connect to the configured PostgreSQL database.

### Run locally

From the repository root, install each service's requirements and run its tests:

```bash
cd voting-service
python -m pip install -r requirements.txt
python -m pytest -q

cd ../results-service
python -m pip install -r requirements.txt
python -m pytest -q
```

### Run inside Docker

From the repository root, run each suite in a Python 3.11 container:

```bash
docker run --rm -v "$PWD:/workspace" -w /workspace/voting-service python:3.11-slim \
  sh -c "pip install -r requirements.txt && pytest -q"

docker run --rm -v "$PWD:/workspace" -w /workspace/results-service python:3.11-slim \
  sh -c "pip install -r requirements.txt && pytest -q"
```

### Jenkins integration

The Jenkins pipeline runs the voting and results pytest suites in separate `python:3.11-slim` containers, using the existing `--volumes-from jenkins` workspace sharing. A test failure fails its stage and prevents the later Docker Image Build stage from running.

## Learning note

This project intentionally does not include Kubernetes manifests, Helm, CI/CD, Redis, RabbitMQ, Kafka, Celery, authentication, monitoring, or cloud-specific configuration. Those can be added later as separate DevOps exercises.
