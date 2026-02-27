import React from "react";

type Props = {
  result: any | null;
};

export const ResultsView: React.FC<Props> = ({ result }) => {
  if (!result) return <div>No results yet.</div>;

  return (
    <div style={{ marginTop: "1rem" }}>
      <h2>Solution</h2>
      <p>
        <strong>n:</strong> {result.n}
      </p>
      <p>
        <strong>Method:</strong> {result.method}
      </p>
      <p>
        <strong>Workers:</strong> {result.workers}
      </p>
      <p>
        <strong>Elapsed:</strong> {result.elapsed_seconds.toFixed(4)} s
      </p>
      <p>
        <strong>Residual norm:</strong> {result.residual_norm.toExponential(4)}
      </p>
      <details>
        <summary>Show solution vector</summary>
        <pre style={{ maxHeight: "300px", overflow: "auto" }}>
{JSON.stringify(result.solution, null, 2)}
        </pre>
      </details>
    </div>
  );
};
