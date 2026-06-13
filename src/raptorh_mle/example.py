from __future__ import annotations

from dataclasses import dataclass

import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler


@dataclass(frozen=True)
class TrainingResult:
    accuracy: float
    rows: int
    features: int


def train_baseline_classifier(
    frame: pd.DataFrame,
    target_column: str,
    random_state: int = 42,
) -> TrainingResult:
    """Train a small baseline classifier for quick notebook experiments."""
    features = frame.drop(columns=[target_column])
    target = frame[target_column]

    x_train, x_test, y_train, y_test = train_test_split(
        features,
        target,
        test_size=0.25,
        stratify=target,
        random_state=random_state,
    )

    model = Pipeline(
        steps=[
            ("scale", StandardScaler()),
            ("classifier", LogisticRegression(max_iter=1_000)),
        ]
    )
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)

    return TrainingResult(
        accuracy=float(accuracy_score(y_test, predictions)),
        rows=len(frame),
        features=features.shape[1],
    )
