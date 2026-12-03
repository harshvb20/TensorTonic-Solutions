import numpy as np

def outer_product(u: list, v: list) -> np.ndarray:
    a=np.asarray(u)
    b=np.asarray(v)

    return (a[:,np.newaxis]*b).astype(np.float64)