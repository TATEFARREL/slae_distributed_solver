import numpy as np
from pathlib import Path

def load_matrix_from_txt(path: str) -> tuple[np.ndarray, np.ndarray]:
    p = Path(path)
    with p.open("r", encoding="utf-8") as f:
        n = int(f.readline().strip())
        data = []
        for _ in range(n):
            row = list(map(float, f.readline().split()))
            data.append(row)
    mat = np.array(data, dtype=float)
    A = mat[:, :-1]
    b = mat[:, -1]
    return A, b

def save_solution_to_txt(path: str, x: np.ndarray) -> None:
    p = Path(path)
    with p.open("w", encoding="utf-8") as f:
        f.write(f"{len(x)}\n")
        for v in x:
            f.write(f"{v:.10f}\n")
