from __future__ import annotations
import pandas as pd
from pathlib import Path
from joblib import dump
from sklearn.ensemble import IsolationForest, RandomForestRegressor
from .data import DATA_DIR, write_demo_csv
from .features import build_features

ARTIFACTS = Path(__file__).resolve().parents[2] / "artifacts"
ARTIFACTS.mkdir(parents=True, exist_ok=True)

def train_models(csv_path: str | None = None) -> None:
    if csv_path is None:
        if not (DATA_DIR / "demo_water_quality.csv").exists():
            write_demo_csv()
        csv_path = DATA_DIR / "demo_water_quality.csv"
    df = pd.read_csv(csv_path)
    X, y = build_features(df)
    # Fit models
    iso = IsolationForest(random_state=42, contamination=0.03)
    iso.fit(X)
    rf = RandomForestRegressor(n_estimators=150, random_state=42)
    rf.fit(X, y)
    dump(iso, ARTIFACTS / "iso.joblib")
    dump(rf, ARTIFACTS / "rf.joblib")
    print("Models saved to artifacts/.")

def main():
    train_models()

if __name__ == "__main__":
    main()
