import React, { useState } from "react";
import axios from "axios";

type Props = {
  onResult: (data: any) => void;
  onLoadingChange?: (loading: boolean) => void;
};

export const SolverForm: React.FC<Props> = ({ onResult, onLoadingChange }) => {
  const [file, setFile] = useState<File | null>(null);
  const [workers, setWorkers] = useState(4);
  const [method, setMethod] = useState<"distributed" | "gauss" | "jordan">(
    "distributed"
  );

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();
    if (!file) return;
    onLoadingChange?.(true);

    const formData = new FormData();
    formData.append("file", file);
    formData.append("workers", String(workers));
    formData.append("method", method);

    try {
      const res = await axios.post("http://localhost:8000/solver/solve", formData, {
        headers: { "Content-Type": "multipart/form-data" },
      });
      onResult(res.data);
    } catch (err) {
      console.error(err);
      alert("Error while solving SLAE");
    } finally {
      onLoadingChange?.(false);
    }
  };

  return (
    <form onSubmit={handleSubmit} style={{ display: "flex", flexDirection: "column", gap: "0.75rem" }}>
      <label>
        Matrix file (.txt):
        <input
          type="file"
          accept=".txt"
          onChange={(e) => setFile(e.target.files?.[0] ?? null)}
        />
      </label>

      <label>
        Workers:
        <input
          type="number"
          min={1}
          max={64}
          value={workers}
          onChange={(e) => setWorkers(Number(e.target.value))}
        />
      </label>

      <label>
        Method:
        <select
          value={method}
          onChange={(e) => setMethod(e.target.value as any)}
        >
          <option value="distributed">Distributed Jordan–Gauss</option>
          <option value="jordan">Sequential Jordan–Gauss</option>
          <option value="gauss">Classical Gauss</option>
        </select>
      </label>

      <button type="submit">Solve SLAE</button>
    </form>
  );
};
