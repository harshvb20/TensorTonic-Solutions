import numpy as np

def solve_linear_system(A: list, b: list) -> np.ndarray:
    return np.linalg.solve(np.asarray(A, dtype=np.float64), np.asarray(b, dtype=np.float64))