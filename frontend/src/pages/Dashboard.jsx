import React from "react";

import StatCard from "../components/StatCard";
import RiskTable from "../components/RiskTable";
import NetworkGraph from "../components/NetworkGraph";


function Dashboard({ result }) {

  if (!result) {
    return (
      <section className="panel">

        <h2>
          FlowTrace Dashboard
        </h2>

        <p>
          Upload a transaction statement to begin analysis.
        </p>

      </section>
    );
  }


  const summary = result.summary || {};

  const transactions =
    summary.transactions ?? 0;

  const accounts =
    summary.accounts ?? 0;

  const suspiciousAccounts =
    summary.suspicious_accounts ?? 0;

  const suspiciousNetworks =
    summary.suspicious_networks ?? 0;


  const graph =
    result.graph || {
      nodes: [],
      edges: []
    };


  const accountList =
    Array.isArray(result.accounts)
      ? result.accounts
      : [];


  const networkList =
    Array.isArray(result.networks)
      ? result.networks
      : [];


  console.log(
    "FlowTrace analysis result:",
    result
  );


  return (
    <>

      {/* Statistics */}

      <section className="stats">

        <StatCard
          title="Transactions"
          value={transactions}
        />

        <StatCard
          title="Accounts"
          value={accounts}
        />

        <StatCard
          title="Suspicious Accounts"
          value={suspiciousAccounts}
          type="danger"
        />

        <StatCard
          title="Suspicious Networks"
          value={suspiciousNetworks}
          type="warning"
        />

      </section>


      {/* Transaction Network */}

      <section className="panel">

        <div className="panel-header">

          <h2>
            Transaction Network
          </h2>


          <div className="legend">

            <span>
              🔵 Low
            </span>

            <span>
              🟡 Medium
            </span>

            <span>
              🟠 High
            </span>

            <span>
              🔴 Critical
            </span>

          </div>

        </div>


        <NetworkGraph
          graph={graph}
        />

      </section>


      {/* Suspicious Accounts */}

      <section className="panel">

        <h2>
          Suspicious Accounts
        </h2>


        <RiskTable
          accounts={accountList}
        />

      </section>


      {/* Suspicious Networks */}

      <section className="panel">

        <h2>
          Potential Suspicious Networks
        </h2>


        {networkList.length === 0 ? (

          <p>
            No connected high-risk network detected.
          </p>

        ) : (

          networkList.map(
            (network, index) => (

              <div
                className="network-card"
                key={
                  network.network_id ?? index
                }
              >

                <div>

                  <strong>
                    Network #
                    {
                      network.network_id ??
                      index + 1
                    }
                  </strong>


                  <p>
                    Members:{" "}

                    {
                      Array.isArray(
                        network.members
                      )
                        ? network.members.join(
                            " → "
                          )
                        : "N/A"
                    }

                  </p>

                </div>


                <strong>
                  Risk:{" "}
                  {
                    network.risk_score ?? 0
                  }
                  /100
                </strong>

              </div>

            )
          )

        )}

      </section>

    </>
  );
}


export default Dashboard;