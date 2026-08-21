import { useState } from "react";

import {
  analyzeStatement
} from "../services/api";


function Upload({
  onAnalysis
}) {

  const [
    file,
    setFile
  ] = useState(null);


  const [
    loading,
    setLoading
  ] = useState(false);


  const [
    error,
    setError
  ] = useState("");


  async function analyze() {

    if (!file) {

      setError(
        "Please select a CSV or XLSX file."
      );

      return;

    }


    try {

      setError("");

      setLoading(true);


      const result =
        await analyzeStatement(
          file
        );


      onAnalysis(result);


    } catch (error) {

      setError(
        error.response
          ?.data
          ?.detail
        ||
        "Analysis failed."
      );

    } finally {

      setLoading(false);

    }

  }


  return (

    <section className="upload-card">

      <h2>
        Analyze Account Statement
      </h2>


      <p>
        Upload a CSV or XLSX
        transaction statement.
      </p>


      <input

        type="file"

        accept=".csv,.xlsx"

        onChange={
          event =>
            setFile(
              event.target.files[0]
            )
        }

      />


      <button
        onClick={analyze}
        disabled={loading}
      >

        {loading
          ? "Analyzing..."
          : "Analyze Transactions"}

      </button>


      {error && (

        <div className="error">

          {error}

        </div>

      )}

    </section>

  );

}


export default Upload;