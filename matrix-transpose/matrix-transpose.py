import numpy as np

def matrix_transpose(A: list) -> np.ndarray:
    row=len(A)
    col=len(A[0])
    arr=[]

    for i in range (col):
        a=[]
        for j in range (row):
            a.append(A[j][i])
        arr.append(a)
    return arr