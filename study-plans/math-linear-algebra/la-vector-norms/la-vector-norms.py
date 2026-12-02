import numpy as np

def vector_norms(v: list) -> np.ndarray:
    arr = np.asarray(v, dtype=np.float64)

    np.abs(arr, out=arr)

    return np.array([
        np.sum(arr),
        np.sqrt(np.dot(arr, arr)),
        np.max(arr)
    ], dtype=np.float64)