from fastapi import APIRouter, UploadFile, File, HTTPException

from services.preprocessing import read_statement

from services.feature_engineering import (
    build_graph,
    calculate_features,
    calculate_holding_time
)

from services.fraud_detection import (
    detect_anomalies
)

from services.risk_scoring import (
    calculate_risk
)

from services.network_analysis import (
    create_cytoscape_graph,
    find_suspicious_networks
)


router = APIRouter(
    prefix="/analysis",
    tags=["Analysis"]
)


@router.post("/")
async def analyze_file(
    file: UploadFile = File(...)
):

    try:

        # ---------------------------------
        # 1. Read uploaded file
        # ---------------------------------

        content = await file.read()

        df = read_statement(
            content,
            file.filename
        )

        if df.empty:
            raise HTTPException(
                status_code=400,
                detail="No valid transactions found."
            )


        # ---------------------------------
        # 2. Build transaction network
        # ---------------------------------

        graph = build_graph(df)


        # ---------------------------------
        # 3. Create account features
        # ---------------------------------

        features = calculate_features(
            df,
            graph
        )


        # ---------------------------------
        # 4. Calculate money holding time
        # ---------------------------------

        holding = calculate_holding_time(df)


        features = features.merge(
            holding,
            on="account",
            how="left"
        ).fillna(0)


        # ---------------------------------
        # 5. AI anomaly detection
        # ---------------------------------

        features = detect_anomalies(
            features
        )


        # ---------------------------------
        # 6. Risk scoring
        # ---------------------------------

        accounts = calculate_risk(
            features
        )


        # ---------------------------------
        # 7. Find suspicious networks
        # ---------------------------------

        networks = find_suspicious_networks(
            graph,
            accounts
        )


        # ---------------------------------
        # 8. Prepare transactions
        # ---------------------------------

        transactions = []

        for row in df.itertuples():

            transactions.append({

                "transaction_id":
                    str(row.transaction_id),

                "sender":
                    str(row.sender),

                "receiver":
                    str(row.receiver),

                "amount":
                    float(row.amount),

                "timestamp":
                    row.timestamp.isoformat()
            })


        # ---------------------------------
        # 9. Create network visualization
        # ---------------------------------

        network_graph = create_cytoscape_graph(
            graph,
            accounts
        )


        # ---------------------------------
        # 10. Summary
        # ---------------------------------

        summary = {

            "transactions":
                len(df),

            "accounts":
                len(graph.nodes),

            "suspicious_accounts":
                sum(
                    account["risk_score"] >= 61
                    for account in accounts
                ),

            "suspicious_networks":
                len(networks)
        }


        # ---------------------------------
        # 11. Return complete result
        # ---------------------------------

        return {

            "summary":
                summary,

            "accounts":
                sorted(
                    accounts,
                    key=lambda x:
                        x["risk_score"],
                    reverse=True
                ),

            "networks":
                networks,

            "transactions":
                transactions,

            "graph":
                network_graph
        }


    except HTTPException:

        raise


    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Analysis failed: {str(e)}"
        )