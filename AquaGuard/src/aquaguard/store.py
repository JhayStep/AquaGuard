from __future__ import annotations
from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field, create_engine, Session, select

ENGINE_URL = "sqlite:///aquaguard.db"
engine = create_engine(ENGINE_URL, echo=False)

class InferenceLog(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    ts: datetime = Field(default_factory=datetime.utcnow, nullable=False)
    temperature: float
    ph: float
    turbidity: float
    conductivity: float
    dissolved_oxygen: float
    wqi_pred: float
    anomaly: bool
    latency_ms: float

def init_db():
    SQLModel.metadata.create_all(engine)

def log_inference(**kwargs):
    with Session(engine) as s:
        s.add(InferenceLog(**kwargs))
        s.commit()

def fetch_recent(limit: int = 50):
    with Session(engine) as s:
        stmt = select(InferenceLog).order_by(InferenceLog.ts.desc()).limit(limit)
        return list(s.exec(stmt))
