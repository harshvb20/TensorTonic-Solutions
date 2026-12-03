import numpy as np

def matrix_determinant(A: list) -> float:
    return np.linalg.det(np.asarray(A,dtype=np.float64))