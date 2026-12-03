import numpy as np

def matrix_vector_multiply(A: list, x: list) -> np.ndarray:
    return np.dot(A,x,).astype(np.float64)