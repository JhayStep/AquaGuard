from __future__ import annotations
import pandas as pd

FEATURES = ["temperature","ph","turbidity","conductivity","dissolved_oxygen"]
TARGET = "water_quality_index"

def build_features(df: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series | None]:
    X = df[FEATURES].copy()
    y = df[TARGET] if TARGET in df.columns else None
    return X, y
