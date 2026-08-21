import {
  useState
} from "react";

import Upload
  from "./pages/Upload";

import Dashboard
  from "./pages/Dashboard";


function App() {

  const [
    result,
    setResult
  ] = useState(null);


  return (

    <div className="app">

      <header className="header">

        <div>

          <h1>
            FlowTrace
          </h1>

          <p>
            AI-Powered Financial Fraud
            Network & Money-Mule Detection
          </p>

        </div>

      </header>


      <main className="container">

        <Upload
          onAnalysis={
            setResult
          }
        />


        <Dashboard
          result={result}
        />

      </main>

    </div>

  );

}


export default App;