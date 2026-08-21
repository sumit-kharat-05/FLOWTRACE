def calculate_risk(
    features
):

    results = []


    for _, row in features.iterrows():

        score = 0

        reasons = []


        # Rapid fund movement

        if (
            row["avg_holding_minutes"]
            <= 10
        ):

            score += 25

            reasons.append(
                "Rapid movement of funds"
            )


        # High transaction activity

        if (
            row["total_transactions"]
            >= 10
        ):

            score += 15

            reasons.append(
                "High transaction frequency"
            )


        # Many counterparties

        if (
            row["unique_senders"]
            >= 5
            or
            row["unique_receivers"]
            >= 5
        ):

            score += 15

            reasons.append(
                "Multiple connected counterparties"
            )


        # Pass-through behavior

        if (
            row["received"] > 0
            and
            row["pass_through_ratio"]
            >= 0.80
        ):

            score += 20

            reasons.append(
                "High pass-through behavior"
            )


        # High-value transactions

        if (
            row["average_amount"]
            >= 50000
        ):

            score += 10

            reasons.append(
                "High-value transactions"
            )


        # ML anomaly

        if (
            row["anomaly"] == 1
        ):

            score += 15

            reasons.append(
                "Unusual behavioral pattern"
            )


        score = min(
            score,
            100
        )


        if score >= 81:

            level = "CRITICAL"

        elif score >= 61:

            level = "HIGH"

        elif score >= 31:

            level = "MEDIUM"

        else:

            level = "LOW"


        if not reasons:

            reasons.append(
                "No major suspicious pattern detected"
            )


        results.append({

            "account":
                row["account"],

            "risk_score":
                int(score),

            "risk_level":
                level,

            "reasons":
                reasons

        })


    return results