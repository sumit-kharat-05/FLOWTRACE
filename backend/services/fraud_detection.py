import numpy as np

from sklearn.ensemble import (
    IsolationForest
)


FEATURE_COLUMNS = [

    "received",
    "sent",
    "incoming_count",
    "outgoing_count",
    "unique_senders",
    "unique_receivers",
    "total_transactions",
    "average_amount",
    "in_degree",
    "out_degree",
    "pass_through_ratio",
    "avg_holding_minutes"

]


def detect_anomalies(
    features
):

    features = features.copy()


    X = features[
        FEATURE_COLUMNS
    ].replace(
        [np.inf, -np.inf],
        0
    ).fillna(0)


    # Small datasets are not suitable
    # for meaningful ML inference.

    if len(features) < 5:

        features[
            "anomaly"
        ] = 0

        features[
            "anomaly_score"
        ] = 0.0

        return features


    contamination = min(
        0.20,
        max(
            0.05,
            1 / len(features)
        )
    )


    model = IsolationForest(

        n_estimators=200,

        contamination=
            contamination,

        random_state=42

    )


    predictions = (
        model.fit_predict(X)
    )


    scores = (
        -model.score_samples(X)
    )


    features[
        "anomaly"
    ] = (
        predictions == -1
    ).astype(int)


    features[
        "anomaly_score"
    ] = scores


    return features