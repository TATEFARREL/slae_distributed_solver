import React, { useState } from "react";
import { SolverForm } from "./components/SolverForm";
import { ResultsView } from "./components/ResultsView";

function App() {
  const [result, setResult] = useState<any | null>(null);
  const [loading, setLoading] = useState(false);

  return (
    <div style={{ maxWidth: "800px", margin: "0 auto", padding: "1.5rem" }}>
      <h1>Distributed SLAE Solver</h1>
      <p>
        Upload a matrix file, choose the method and number of workers, and run the
        distributed Jordan–Gauss solver.
      </p>
      <SolverForm onResult={setResult} onLoadingChange={setLoading} />
      {loading && <p>Solving... please wait.</p>}
      <ResultsView result={result} />
    </div>
  );
}

export default App;
