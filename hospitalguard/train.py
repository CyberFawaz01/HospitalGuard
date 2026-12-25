
from pathlib import Path
import json
import joblib
import pandas as pd

from sklearn.ensemble import RandomForestClassifier, IsolationForest
from sklearn.model_selection import train_test_split
from sklearn.metrics import (
    precision_score,
    recall_score,
    f1_score,
    accuracy_score,
    confusion_matrix,
)

from .features import matrix, validate

B = Path(__file__).resolve().parents[1]
DATA = B / "data" / "synthetic_access_events.csv"
M = B / "models"


def rules(df):
    return (
        (df.failed_logins >= 3)
        | (df.records_per_session >= 12)
        | (df.unusual_device == 1)
        | ((df.on_duty == 0) & (df.emergency_access == 0))
        | (df.location_confidence < 0.35)
        | (df.bulk_export == 1)
    ).astype(int)


def train():
    df = pd.read_csv(DATA)
    validate(df)

    X = matrix(df)
    y = df.label.astype(int)

    Xtr, Xte, ytr, yte, dtr, dte = train_test_split(
        X,
        y,
        df,
        test_size=0.25,
        random_state=17,
        stratify=y,
    )

    rf = RandomForestClassifier(
        n_estimators=120,
        max_depth=12,
        class_weight="balanced",
        random_state=17,
        n_jobs=-1,
    )
    rf.fit(Xtr, ytr)

    iso = IsolationForest(
        n_estimators=120,
        contamination=float(ytr.mean()),
        random_state=17,
    )
    iso.fit(Xtr)

    preds = {
        "Rule-based": rules(dte),
        "Random Forest": rf.predict(Xte),
        "Isolation Forest": (iso.predict(Xte) == -1).astype(int),
    }

    metrics = {}

    for k, p in preds.items():
        metrics[k] = {
            "precision": round(float(precision_score(yte, p, zero_division=0)), 3),
            "recall": round(float(recall_score(yte, p, zero_division=0)), 3),
            "f1": round(float(f1_score(yte, p, zero_division=0)), 3),
            "accuracy": round(float(accuracy_score(yte, p)), 3),
            "confusion_matrix": confusion_matrix(yte, p).tolist(),
        }

    M.mkdir(exist_ok=True)

    joblib.dump(
        {"model": rf, "columns": list(X.columns)},
        M / "rf.joblib",
    )

    joblib.dump(
        {"model": iso, "columns": list(X.columns)},
        M / "iso.joblib",
    )

    (M / "metrics.json").write_text(
        json.dumps(metrics, indent=2)
    )

    print(json.dumps(metrics, indent=2))

    return metrics


if __name__ == "__main__":
    train()
