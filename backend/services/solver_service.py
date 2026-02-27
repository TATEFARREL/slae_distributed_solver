import time
import numpy as np
from pathlib import Path

from src.core.matrix_io import load_matrix_from_txt
from src.core.gauss import gauss_solve
from src.core.jordan_gauss import jordan_gauss_solve
from src.distributed.coordinator import distributed_jordan_gauss
from src.utils.validator import residual_norm

def solve_matrix_file(path: str, method: str, workers: int) -> dict:
    A, b = load_matrix_from_txt(path)
    start = time.perf_counter()

    if method == "distributed":
        x = distributed_jordan_gauss(A, b, n_workers=workers)
    elif method == "gauss":
        x = gauss_solve(A, b)
    elif method == "jordan":
        x = jordan_gauss_solve(A, b)
    else:
        raise ValueError(f"Unknown method: {method}")

    elapsed = time.perf_counter() - start
    r = residual_norm(A, b, x)
    return {
        "n": A.shape[0],
        "method": method,
        "workers": workers,
        "solution": x.tolist(),
        "elapsed_seconds": elapsed,
        "residual_norm": float(r),
    }
