import os
import pickle

import pandas as pd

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


def train_model(
    input_csv="training_features.csv"
):

    if not os.path.exists(
        input_csv
    ):

        print(
            f"{input_csv} not found."
        )

        print(
            "The live prototype uses "
            "Isolation Forest directly."
        )

        return


    df = pd.read_csv(
        input_csv
    )


    X = df[
        FEATURE_COLUMNS
    ].fillna(0)


    model = IsolationForest(

        n_estimators=200,

        contamination=0.10,

        random_state=42

    )


    model.fit(X)


    os.makedirs(
        "ml",
        exist_ok=True
    )


    with open(
        "ml/model.pkl",
        "wb"
    ) as file:

        pickle.dump(
            model,
            file
        )


    print(
        "Model saved to ml/model.pkl"
    )


if __name__ == "__main__":

    train_model()