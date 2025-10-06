[![CI](https://github.com/JhayStep/AquaGuard/actions/workflows/ci.yml/badge.svg)](https://github.com/JhayStep/AquaGuard/actions/workflows/ci.yml)
# AquaGuard — Water Quality Monitoring & Anomaly Detection (Python)

A professional, end‑to‑end Python project you can showcase on a résumé. It includes:
- **Model training** (RandomForestRegressor for a target metric + **IsolationForest** for anomaly detection)
- **FastAPI** microservice for predictions and anomaly flags
- **Streamlit** dashboard for quick visualization and manual checks
- **SQLModel + SQLite** for storing inference logs and metrics
- **Tests** with `pytest`
- **Dockerfile** & **docker-compose** for easy containerized runs
- **GitHub Actions** CI to run tests on every push

## Quickstart

### 1) Setup (local)
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -e .
aquaguard-demo-data  # writes demo CSV to data/demo_water_quality.csv
aquaguard-train     # trains models and writes to artifacts/
aquaguard-api       # starts FastAPI (http://127.0.0.1:8000)
```

### 2) Streamlit dashboard
```bash
streamlit run src/aquaguard/dashboard.py
```

### 3) Docker
```bash
docker build -t aquaguard .
docker run -p 8000:8000 aquaguard
# Streamlit (optional) via docker-compose:
docker compose up
```

### 4) API Examples
- Swagger UI: `http://127.0.0.1:8000/docs`
- Predict:
```bash
curl -X POST http://127.0.0.1:8000/predict -H "Content-Type: application/json" -d '{
  "temperature": 12.3, "ph": 7.1, "turbidity": 1.5, "conductivity": 230.0, "dissolved_oxygen": 8.2
}'
```

## Repo Layout
```
AquaGuard/
  ├─ src/aquaguard/
  │   ├─ __init__.py
  │   ├─ data.py           # demo data IO
  │   ├─ features.py       # preprocessing / feature engineering
  │   ├─ training.py       # model training CLI
  │   ├─ api.py            # FastAPI service
  │   ├─ store.py          # SQLModel database
  │   └─ dashboard.py      # Streamlit UI
  ├─ tests/
  │   └─ test_smoke.py
  ├─ .github/workflows/ci.yml
  ├─ Dockerfile
  ├─ docker-compose.yml
  ├─ pyproject.toml
  └─ README.md
```

## Talking Points for Your Résumé
- **Designed** and implemented an end‑to‑end ML system for water quality monitoring.
- **Built** FastAPI microservice with input validation (Pydantic) and Swagger docs.
- **Developed** a Streamlit dashboard enabling rapid anomaly triage.
- **Productionized** with Docker and CI (pytest) for reliability.
- **Logged** inferences and latency to SQLite for observability and audits.

> Replace “Your Name” in `pyproject.toml`, add your own data, and extend feature engineering or model choice to match your goals.
