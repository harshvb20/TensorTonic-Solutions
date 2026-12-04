import numpy as np

def svd(A: list) -> dict:
    U, s, Vh = np.linalg.svd(np.asarray(A, dtype=np.float64), full_matrices=False)
    return {"U":U, "s":s, "Vt":Vh}