import networkx as nx


def create_cytoscape_graph(
    graph,
    risk_results
):

    risk_map = {

        item["account"]:
            item

        for item in risk_results

    }


    nodes = []


    for account in graph.nodes():

        risk = risk_map.get(
            account,
            {}
        )


        nodes.append({

            "data": {

                "id": account,

                "label": account,

                "risk":
                    risk.get(
                        "risk_score",
                        0
                    ),

                "level":
                    risk.get(
                        "risk_level",
                        "LOW"
                    )

            }

        })


    edges = []


    for source, target, data in (
        graph.edges(
            data=True
        )
    ):

        edges.append({

            "data": {

                "id":
                    f"{source}-{target}",

                "source":
                    source,

                "target":
                    target,

                "amount":
                    float(
                        data["amount"]
                    ),

                "count":
                    int(
                        data["count"]
                    )

            }

        })


    return {
        "nodes": nodes,
        "edges": edges
    }


def find_suspicious_networks(
    graph,
    risk_results
):

    high_risk = {

        item["account"]

        for item in risk_results

        if item["risk_score"] >= 61

    }


    suspicious_graph = (
        graph.subgraph(
            high_risk
        ).copy()
    )


    undirected = (
        suspicious_graph
        .to_undirected()
    )


    components = list(
        nx.connected_components(
            undirected
        )
    )


    networks = []


    network_id = 1


    risk_map = {

        item["account"]:
            item["risk_score"]

        for item in risk_results

    }


    for component in components:

        if len(component) < 2:
            continue


        members = list(
            component
        )


        scores = [

            risk_map.get(
                account,
                0
            )

            for account in members

        ]


        average_score = int(
            sum(scores)
            /
            len(scores)
        )


        networks.append({

            "network_id":
                network_id,

            "members":
                members,

            "risk_score":
                average_score,

            "risk_level":

                (
                    "CRITICAL"

                    if average_score >= 81

                    else "HIGH"
                )

        })


        network_id += 1


    return networks