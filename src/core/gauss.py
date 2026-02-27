import numpy as np

def gauss_solve(A: np.ndarray, b: np.ndarray) -> np.ndarray:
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

        A[k] = A[k] / A[k, k]
        b[k] = b[k] / A[k, k]

        for i in range(k + 1, n):
            factor = A[i, k]
            A[i] -= factor * A[k]
            b[i] -= factor * b[k]

    x = np.zeros_like(b)
    for i in range(n - 1, -1, -1):
        x[i] = b[i] - np.dot(A[i, i + 1:], x[i + 1:])
    return x
