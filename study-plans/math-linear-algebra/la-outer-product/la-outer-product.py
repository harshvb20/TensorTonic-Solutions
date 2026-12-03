import numpy as np

def outer_product(u: list, v: list) -> np.ndarray:
    a=np.asarray(u)
    b=np.asarray(v)

    return (np.outer(a,b)).astype(np.float64)