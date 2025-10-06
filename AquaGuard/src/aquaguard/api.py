from __future__ import annotations
from fastapi import FastAPI
from pydantic import BaseModel, Field
from joblib import load
from pathlib import Path
import time
import numpy as np
from .features import FEATURES
from .store import init_db, log_inference

ARTIFACTS = Path(__file__).resolve().parents[2] / "artifacts"

class InputRow(BaseModel):
    temperature: float = Field(..., description="Water temperature (°C)")
    ph: float = Field(..., ge=0, le=14, description="pH level")
    turbidity: float = Field(..., ge=0, description="Turbidity (NTU)")
    conductivity: float = Field(..., ge=0, description="Conductivity (µS/cm)")
    dissolved_oxygen: float = Field(..., ge=0, description="Dissolved oxygen (mg/L)")

class OutputRow(BaseModel):
    wqi_pred: float
    anomaly: bool
    latency_ms: float

app = FastAPI(title="AquaGuard API", version="0.1.0")

iso = None
rf = None

def load_models():
    global iso, rf
    if iso is None or rf is None:
        iso = load(ARTIFACTS / "iso.joblib")
        rf = load(ARTIFACTS / "rf.joblib")

@app.on_event("startup")
def startup_event():
    init_db()
    load_models()

@app.post("/predict", response_model=OutputRow)
def predict(row: InputRow):
    t0 = time.perf_counter()
    x = np.array([[getattr(row, f) for f in FEATURES]])
    # ensure models are loaded
    load_models()
    anomaly_pred = (iso.predict(x)[0] == -1)
    wqi = float(rf.predict(x)[0])
    latency_ms = (time.perf_counter() - t0) * 1000
    log_inference(
        temperature=row.temperature, ph=row.ph, turbidity=row.turbidity,
        conductivity=row.conductivity, dissolved_oxygen=row.dissolved_oxygen,
        wqi_pred=wqi, anomaly=bool(anomaly_pred), latency_ms=latency_ms
    )
    return OutputRow(wqi_pred=wqi, anomaly=bool(anomaly_pred), latency_ms=latency_ms)

def main():
    import uvicorn
    uvicorn.run("aquaguard.api:app", host="0.0.0.0", port=8000, reload=False)
