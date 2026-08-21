import StatCard
  from "../components/StatCard";

import RiskTable
  from "../components/RiskTable";

import NetworkGraph
  from "../components/NetworkGraph";


function Dashboard({
  result
}) {

  if (!result) {

    return (

      <section className="panel">

        <h2>
          FlowTrace Dashboard
        </h2>

        <p>
          Upload a transaction
          statement to begin analysis.
        </p>

      </section>

    );

  }


  return (

    <>

      <section className="stats">

        <StatCard
          title="Transactions"
          value={
            result.summary
              .transactions
          }
        />


        <StatCard
          title="Accounts"
          value={
            result.summary
              .accounts
          }
        />


        <StatCard
          title="Suspicious Accounts"
          value={
            result.summary
              .suspicious_accounts
          }
          type="danger"
        />


        <StatCard
          title="Suspicious Networks"
          value={
            result.summary
              .suspicious_networks
          }
          type="warning"
        />

      </section>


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
          graph={
            result.graph
          }
        />

      </section>


      <section className="panel">

        <h2>
          Suspicious Accounts
        </h2>


        <RiskTable
          accounts={
            result.accounts
          }
        />

      </section>


      <section className="panel">

        <h2>
          Potential Suspicious Networks
        </h2>


        {result.networks.length === 0 ? (

          <p>
            No connected high-risk
            network detected.
          </p>

        ) : (

          result.networks.map(
            network => (

              <div
                className="network-card"
                key={
                  network.network_id
                }
              >

                <div>

                  <strong>
                    Network #
                    {
                      network.network_id
                    }
                  </strong>

                  <p>
                    Members:{" "}
                    {
                      network.members.join(
                        " → "
                      )
                    }
                  </p>

                </div>


                <strong>
                  Risk:{" "}
                  {
                    network.risk_score
                  }/100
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