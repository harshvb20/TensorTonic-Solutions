import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    row=len(A)
    col=len(A[0])
    arr=np.empty((col,row), dtype=np.array(A).dtype)

    for i in range (row):
        for j in range (col):
            arr[j][i]=A[i][j]

    return arr