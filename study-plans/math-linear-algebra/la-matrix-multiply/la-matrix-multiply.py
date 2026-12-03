import numpy as np

def matrix_multiply(A: list, B: list) -> np.ndarray:
    a=np.array(A)
    b=np.array(B)
    return (a@b).astype(np.float64)