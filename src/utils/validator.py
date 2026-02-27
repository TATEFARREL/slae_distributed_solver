import numpy as np

def residual_norm(A: np.ndarray, b: np.ndarray, x: np.ndarray) -> float:
    r = A @ x - b
    return float(np.linalg.norm(r, ord=2))
