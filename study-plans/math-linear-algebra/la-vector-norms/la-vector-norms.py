import numpy as np

def vector_norms(v: list) -> np.ndarray:
    """
    Returns a float64 array containing the L1, L2, and infinity norms.
    """

    arr= np.abs(np.asarray(v).astype(np.float64))
    return np.asarray([np.sum(arr), np.sqrt(np.dot(arr,arr)), np.max(arr)])