function RiskTable({
  accounts
}) {

  const suspicious =
    accounts.filter(
      account =>
        account.risk_score >= 31
    );


  if (
    suspicious.length === 0
  ) {

    return (

      <p>
        No suspicious accounts
        detected.
      </p>

    );

  }


  return (

    <div className="table-wrapper">

      <table>

        <thead>

          <tr>

            <th>
              Account
            </th>

            <th>
              Risk Score
            </th>

            <th>
              Risk Level
            </th>

            <th>
              Reasons
            </th>

          </tr>

        </thead>


        <tbody>

          {suspicious.map(
            account => (

              <tr
                key={
                  account.account
                }
              >

                <td>

                  <strong>
                    {account.account}
                  </strong>

                </td>


                <td>

                  <strong>
                    {
                      account.risk_score
                    }
                    /100
                  </strong>

                </td>


                <td>

                  <span
                    className={
                      "badge " +
                      account
                        .risk_level
                        .toLowerCase()
                    }
                  >

                    {
                      account
                        .risk_level
                    }

                  </span>

                </td>


                <td>

                  <ul>

                    {account.reasons.map(
                      (
                        reason,
                        index
                      ) => (

                        <li
                          key={index}
                        >
                          {reason}
                        </li>

                      )
                    )}

                  </ul>

                </td>

              </tr>

            )
          )}

        </tbody>

      </table>

    </div>

  );
}


export default RiskTable;