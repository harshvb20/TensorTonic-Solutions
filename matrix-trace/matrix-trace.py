import numpy as np

def matrix_trace(A: list) -> float:
    s=0.0
    for i in range (len(A)): s+=A[i][i]
    return s