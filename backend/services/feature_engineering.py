import numpy as np
import pandas as pd
import networkx as nx


def build_graph(df):

    graph = nx.DiGraph()

    for _, row in df.iterrows():

        sender = row["sender"]
        receiver = row["receiver"]

        amount = float(
            row["amount"]
        )

        if graph.has_edge(
            sender,
            receiver
        ):

            graph[sender][receiver][
                "amount"
            ] += amount

            graph[sender][receiver][
                "count"
            ] += 1

        else:

            graph.add_edge(
                sender,
                receiver,
                amount=amount,
                count=1
            )

    return graph


def calculate_features(
    df,
    graph
):

    accounts = set(
        df["sender"].tolist()
        +
        df["receiver"].tolist()
    )

    rows = []


    for account in accounts:

        incoming = df[
            df["receiver"] == account
        ]

        outgoing = df[
            df["sender"] == account
        ]


        received = incoming[
            "amount"
        ].sum()

        sent = outgoing[
            "amount"
        ].sum()


        incoming_count = len(
            incoming
        )

        outgoing_count = len(
            outgoing
        )


        unique_senders = incoming[
            "sender"
        ].nunique()

        unique_receivers = outgoing[
            "receiver"
        ].nunique()


        total_transactions = (
            incoming_count
            +
            outgoing_count
        )


        amounts = pd.concat(
            [
                incoming["amount"],
                outgoing["amount"]
            ]
        )


        average_amount = (
            amounts.mean()
            if len(amounts) > 0
            else 0
        )


        pass_through_ratio = (
            sent / received
            if received > 0
            else 0
        )


        rows.append({

            "account": account,

            "received": float(
                received
            ),

            "sent": float(
                sent
            ),

            "incoming_count":
                incoming_count,

            "outgoing_count":
                outgoing_count,

            "unique_senders":
                unique_senders,

            "unique_receivers":
                unique_receivers,

            "total_transactions":
                total_transactions,

            "average_amount":
                float(
                    average_amount
                ),

            "in_degree":
                graph.in_degree(
                    account
                ),

            "out_degree":
                graph.out_degree(
                    account
                ),

            "pass_through_ratio":
                float(
                    min(
                        pass_through_ratio,
                        2
                    )
                )
        })


    return pd.DataFrame(rows)


def calculate_holding_time(df):

    incoming = df[
        [
            "receiver",
            "timestamp"
        ]
    ].rename(
        columns={
            "receiver": "account",
            "timestamp":
                "incoming_time"
        }
    )


    outgoing = df[
        [
            "sender",
            "timestamp"
        ]
    ].rename(
        columns={
            "sender": "account",
            "timestamp":
                "outgoing_time"
        }
    )


    results = []


    for account in (
        set(df["sender"])
        |
        set(df["receiver"])
    ):

        inc = incoming[
            incoming["account"] == account
        ].sort_values(
            "incoming_time"
        )


        out = outgoing[
            outgoing["account"] == account
        ].sort_values(
            "outgoing_time"
        )


        holding_times = []


        for _, outgoing_row in out.iterrows():

            previous = inc[
                inc["incoming_time"]
                <=
                outgoing_row[
                    "outgoing_time"
                ]
            ]


            if len(previous) == 0:
                continue


            last_incoming = (
                previous.iloc[-1]
            )


            minutes = (
                outgoing_row[
                    "outgoing_time"
                ]
                -
                last_incoming[
                    "incoming_time"
                ]
            ).total_seconds() / 60


            if minutes >= 0:

                holding_times.append(
                    minutes
                )


        average = (
            np.mean(holding_times)
            if holding_times
            else 1440
        )


        results.append({

            "account": account,

            "avg_holding_minutes":
                float(average)

        })


    return pd.DataFrame(
        results
    )