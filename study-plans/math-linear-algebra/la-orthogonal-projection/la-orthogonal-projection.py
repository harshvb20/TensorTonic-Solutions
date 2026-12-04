import numpy as np

def projection_matrix(A: list) -> np.ndarray:
    A = np.asarray(A, dtype=np.float64)
    P = A @ np.linalg.solve(A.T @ A, A.T)

    return P