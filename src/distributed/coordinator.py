import numpy as np
from multiprocessing import Pool, cpu_count
from .worker import process_block

def distributed_jordan_gauss(A: np.ndarray, b: np.ndarray, n_workers: int | None = None) -> np.ndarray:
    n = A.shape[0]
    if n_workers is None:
        n_workers = min(cpu_count(), 8)

    A = A.astype(float).copy()
    b = b.astype(float).copy()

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

        indices = [i for i in range(n) if i != k]
        chunks = np.array_split(indices, n_workers)

        tasks = []
        for chunk in chunks:
            if len(chunk) == 0:
                continue
            tasks.append((A[chunk], b[chunk], A[k].copy(), b[k].item(), chunk))

        with Pool(processes=n_workers) as pool:
            results = pool.map(process_block, tasks)

        for updated_A_block, updated_b_block, rows_idx in results:
            A[rows_idx] = updated_A_block
            b[rows_idx] = updated_b_block

    return b
