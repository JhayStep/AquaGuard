AquaGuard — Water Quality Monitoring & Anomaly Detection
🌊 Overview

AquaGuard is an end-to-end Python project designed for analyzing and predicting water quality using machine learning.
It combines FastAPI, Streamlit, and scikit-learn to deliver real-time analytics, anomaly detection, and data visualization in one modern platform.

🧠 Key Features

Machine Learning Models:
Uses RandomForestRegressor for predicting Water Quality Index (WQI) and IsolationForest for anomaly detection.

FastAPI Microservice:
Serves predictions through a RESTful API with live Swagger documentation.

Streamlit Dashboard:
Interactive visualization for monitoring readings and flagged anomalies.

SQLite + SQLModel:
Stores predictions, timestamps, and performance metrics.

Dockerized & CI-Ready:
Fully containerized setup with GitHub Actions and pytest for continuous integration.

⚙️ Tech Stack
Category	Tools
Language	Python 3.11
Backend	FastAPI
Frontend	Streamlit
ML	scikit-learn, Pandas, NumPy
Database	SQLite, SQLModel
DevOps	Docker, GitHub Actions, Pytest
AquaGuard/
│
├── src/aquaguard/
│   ├── api.py           # FastAPI service
│   ├── dashboard.py     # Streamlit dashboard
│   ├── training.py      # Model training pipeline
│   ├── data.py          # Demo dataset generator
│   ├── features.py      # Feature extraction
│   └── store.py         # SQLite + SQLModel logging
│
├── tests/               # Unit tests (pytest)
├── .github/workflows/   # CI configuration
├── Dockerfile
├── docker-compose.yml
├── pyproject.toml
└── README.md
This project is licensed under the MIT License.
You are free to modify and use it for personal, academic, or professional purposes.

💬 Author

Jhaydn Steplight
📍 Lacey, WA
🎓 Saint Martin’s University — Computer Science Major
Ballislife322004@gmail.com
