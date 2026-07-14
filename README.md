# Task Management API

A REST API for managing personal tasks, built with **FastAPI** and **PostgreSQL**, fully containerized with **Docker** and deployable to **Kubernetes**.

Built as a hands-on learning project to practice backend development, authentication, containerization, and container orchestration.

---

## Features

- 🔐 **User authentication** — signup/login with hashed passwords and JWT tokens
- ✅ **Task CRUD** — create, read, update, and delete tasks
- 🔍 **Filtering** — filter tasks by status (`pending`, `in_progress`, `completed`)
- 🐳 **Dockerized** — runs locally with a single `docker compose up`
- ☸️ **Kubernetes-ready** — full set of manifests for deployment to any Kubernetes cluster (tested on Minikube)
- 📄 **Auto-generated API docs** — interactive Swagger UI at `/docs`

---

## Tech Stack

| Layer | Technology |
|---|---|
| API framework | [FastAPI](https://fastapi.tiangolo.com/) |
| Database | PostgreSQL 16 |
| ORM | SQLAlchemy 2.0 |
| Auth | JWT (`python-jose`) + bcrypt password hashing (`passlib`) |
| Containerization | Docker, Docker Compose |
| Orchestration | Kubernetes (manifests included, tested on Minikube) |

---

## Project Structure

```
taskapi/
├── app/
│   ├── main.py          # FastAPI app instance and route definitions
│   ├── database.py      # SQLAlchemy engine/session setup
│   ├── models.py        # Database table definitions (User, Task)
│   ├── schemas.py        # Pydantic request/response models
│   ├── auth.py            # Password hashing + JWT creation/verification
│   └── crud.py            # Reusable database operations
├── k8s/
│   ├── postgres-secret.yaml       # DB credentials + JWT secret
│   ├── postgres-pvc.yaml          # Persistent storage for Postgres
│   ├── postgres-deployment.yaml   # Postgres Deployment
│   ├── postgres-service.yaml      # Internal-only Service for Postgres
│   ├── app-deployment.yaml        # FastAPI app Deployment (2 replicas)
│   └── app-service.yaml           # NodePort Service exposing the app
├── Dockerfile
├── docker-compose.yml
└── requirements.txt
```

---

## API Endpoints

| Method | Endpoint | Description | Auth required |
|---|---|---|---|
| GET | `/health` | Health check | No |
| POST | `/auth/signup` | Create a new user account | No |
| POST | `/auth/login` | Log in and receive a JWT access token | No |
| POST | `/tasks` | Create a new task | Yes |
| GET | `/tasks` | List tasks (optionally filter by `?status=`) | Yes |
| GET | `/tasks/{id}` | Get a single task | Yes |
| PATCH | `/tasks/{id}` | Update a task | Yes |
| DELETE | `/tasks/{id}` | Delete a task | Yes |

Full interactive documentation is available at `/docs` once the app is running.

---

## Running Locally with Docker Compose

**Prerequisites:** Docker Desktop installed and running.

```bash
git clone https://github.com/avipama/taskapi.git
cd taskapi
docker compose up --build
```

This starts two containers:
- `db` — PostgreSQL, with data persisted in a Docker volume
- `app` — the FastAPI app, available at `http://localhost:8000`

Open **http://localhost:8000/docs** to try out the API interactively.

### Quick test via curl

```bash
# Sign up
curl -X POST http://localhost:8000/auth/signup \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"testpass123"}'

# Log in
curl -X POST http://localhost:8000/auth/login \
  -d "username=test@example.com&password=testpass123"

# Create a task (replace YOUR_TOKEN with the access_token from login)
curl -X POST http://localhost:8000/tasks \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"title":"Learn Kubernetes","status":"in_progress"}'
```

> **Windows PowerShell users:** use `curl.exe` instead of `curl` (PowerShell aliases `curl` to `Invoke-WebRequest`, which uses different syntax).

---

## Deploying to Kubernetes (Minikube)

**Prerequisites:** Minikube and `kubectl` installed.

```bash
# 1. Start Minikube
minikube start --driver=docker

# 2. Build the app image
docker build -t taskapi:1.0 .

# 3. Load the image into Minikube (since it's not pushed to a registry)
minikube image load taskapi:1.0

# 4. Apply all manifests
kubectl apply -f k8s/postgres-secret.yaml
kubectl apply -f k8s/postgres-pvc.yaml
kubectl apply -f k8s/postgres-deployment.yaml
kubectl apply -f k8s/postgres-service.yaml
kubectl apply -f k8s/app-deployment.yaml
kubectl apply -f k8s/app-service.yaml

# 5. Watch pods come up
kubectl get pods --watch

# 6. Get the URL to access the app
minikube service taskapi-service --url
```

Open `<printed-url>/docs` in your browser to use the API — now running fully inside Kubernetes with 2 replicas of the app and a Postgres instance backed by persistent storage.

### What each manifest does

| File | Purpose |
|---|---|
| `postgres-secret.yaml` | Stores DB credentials and JWT signing key (base64-encoded) |
| `postgres-pvc.yaml` | Reserves persistent disk space so Postgres data survives pod restarts |
| `postgres-deployment.yaml` | Runs the Postgres container, wired to the Secret and PVC |
| `postgres-service.yaml` | Internal-only address so the app can reach Postgres by hostname `postgres` |
| `app-deployment.yaml` | Runs 2 replicas of the FastAPI app, with liveness/readiness probes on `/health` |
| `app-service.yaml` | Exposes the app outside the cluster via NodePort |

---

## Environment Variables

| Variable | Description | Default (docker-compose) |
|---|---|---|
| `DB_USER` | PostgreSQL username | `taskuser` |
| `DB_PASSWORD` | PostgreSQL password | `taskpass` |
| `DB_HOST` | PostgreSQL hostname | `db` (Compose) / `postgres` (K8s) |
| `DB_PORT` | PostgreSQL port | `5432` |
| `DB_NAME` | Database name | `taskdb` |
| `JWT_SECRET_KEY` | Secret key used to sign JWT tokens | *(set your own in production!)* |

---

## Notes & Known Quirks

- `passlib==1.7.4` requires `bcrypt==4.0.1` pinned exactly — newer `bcrypt` versions break password hashing.
- On Windows, Docker Compose's newer "Bake" build system can throw a `NotFound: forwarding Ping` error. If this happens, run `$env:COMPOSE_BAKE="false"` before `docker compose up --build`.
- Kubernetes Secrets are base64-**encoded**, not encrypted — fine for local/learning use, but use a proper secrets manager in production.

---

## License

MIT
