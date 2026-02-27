import numpy as np

def jordan_gauss_solve(A: np.ndarray, b: np.ndarray) -> np.ndarray:
    A = A.astype(float).copy()
    b = b.astype(float).copy()
    n = A.shape[0]

    for k in range(n):
        pivot = np.argmax(np.abs(A[k:, k])) + k
        if A[pivot, k] == 0:
            raise ValueError("Matrix is singular")
        if pivot != k:
            A[[k, pivot]] = A[[pivot, k]]
            b[[k, pivot]] = b[[pivot, k]]

        pivot_val = A[k, k]
        A[k] /= pivot_val
        b[k] /= pivot_val

        mask = np.ones(n, dtype=bool)
        mask[k] = False
        factors = A[mask, k].copy().reshape(-1, 1)
        A[mask] -= factors * A[k]
        b[mask] -= factors[:, 0] * b[k]

    return b
