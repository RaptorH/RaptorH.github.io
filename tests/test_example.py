import pandas as pd

from raptorh_mle.example import train_baseline_classifier


def test_train_baseline_classifier_returns_metrics():
    frame = pd.DataFrame(
        {
            "feature_a": [0.1, 0.2, 0.8, 0.9, 0.15, 0.85, 0.25, 0.75],
            "feature_b": [1, 1, 3, 3, 1, 3, 1, 3],
            "target": [0, 0, 1, 1, 0, 1, 0, 1],
        }
    )

    result = train_baseline_classifier(frame, "target")

    assert result.rows == 8
    assert result.features == 2
    assert 0.0 <= result.accuracy <= 1.0
