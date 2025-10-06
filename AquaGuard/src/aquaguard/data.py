from __future__ import annotations
import pandas as pd
from pathlib import Path
import numpy as np

DATA_DIR = Path(__file__).resolve().parents[2] / "data"
DATA_DIR.mkdir(parents=True, exist_ok=True)

def write_demo_csv(path: str | None = None, n: int = 1000) -> str:
    """Generate a synthetic water quality dataset for development/demo."""
    rng = np.random.default_rng(42)
    df = pd.DataFrame({
        "temperature": rng.normal(12.0, 3.0, n),
        "ph": rng.normal(7.2, 0.3, n).clip(6.5, 8.5),
        "turbidity": np.abs(rng.normal(1.0, 0.6, n)),
        "conductivity": rng.normal(250.0, 80.0, n).clip(50, 1000),
        "dissolved_oxygen": rng.normal(8.0, 1.5, n).clip(2, 14),
    })
    # Create a target (e.g., predicted 'water_quality_index')
    wqi = 100 - (df["turbidity"]*5 + np.abs(df["ph"]-7)*8 + (df["temperature"]-12).abs()*2)
    df["water_quality_index"] = wqi.clip(0, 100)
    # Inject some anomalies
    idx = rng.choice(n, size=int(0.03*n), replace=False)
    df.loc[idx, ["turbidity","ph","conductivity","dissolved_oxygen"]] *= rng.uniform(1.8, 2.5, size=(len(idx),1))
    out = DATA_DIR / "demo_water_quality.csv"
    out_str = str(Path(path) if path else out)
    df.to_csv(out_str, index=False)
    print(f"Wrote demo dataset to {out_str}")
    return out_str
