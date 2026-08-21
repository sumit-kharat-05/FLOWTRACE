from io import BytesIO

import pandas as pd


REQUIRED_COLUMNS = {
    "transaction_id",
    "sender",
    "receiver",
    "amount",
    "timestamp"
}


def read_statement(
    file_bytes: bytes,
    filename: str
):

    filename = filename.lower()

    if filename.endswith(".csv"):

        df = pd.read_csv(
            BytesIO(file_bytes)
        )

    elif filename.endswith(".xlsx"):

        df = pd.read_excel(
            BytesIO(file_bytes)
        )

    else:

        raise ValueError(
            "Only CSV and XLSX files are supported."
        )


    # Normalize column names

    df.columns = [
        str(column)
        .strip()
        .lower()
        .replace(" ", "_")
        for column in df.columns
    ]


    missing = (
        REQUIRED_COLUMNS
        - set(df.columns)
    )

    if missing:

        raise ValueError(
            "Missing columns: "
            + ", ".join(
                sorted(missing)
            )
        )


    # Clean account names

    df["sender"] = (
        df["sender"]
        .astype(str)
        .str.strip()
    )

    df["receiver"] = (
        df["receiver"]
        .astype(str)
        .str.strip()
    )


    # Amount

    df["amount"] = pd.to_numeric(
        df["amount"],
        errors="coerce"
    )


    # Timestamp

    df["timestamp"] = pd.to_datetime(
        df["timestamp"],
        errors="coerce"
    )


    # Remove invalid rows

    df = df.dropna(
        subset=[
            "transaction_id",
            "sender",
            "receiver",
            "amount",
            "timestamp"
        ]
    )


    df = df[
        df["amount"] > 0
    ]


    # Remove duplicate transactions

    df = df.drop_duplicates(
        subset=["transaction_id"]
    )


    return df.reset_index(
        drop=True
    )