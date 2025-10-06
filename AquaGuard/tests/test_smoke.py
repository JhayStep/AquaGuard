from aquaguard.training import train_models
from pathlib import Path

def test_training_creates_artifacts(tmp_path, monkeypatch):
    monkeypatch.setattr("aquaguard.training.ARTIFACTS", tmp_path)
    train_models()
    assert (tmp_path / "iso.joblib").exists()
    assert (tmp_path / "rf.joblib").exists()
