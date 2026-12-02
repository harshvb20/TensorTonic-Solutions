import numpy as np

def vector_norms(v: list) -> np.ndarray:
    l1 = 0.0
    l2 = 0.0
    linf = 0.0

    for x in v:
        a = abs(x)
        l1 += a
        l2 += x * x
        if a > linf:
            linf = a

    return np.asarray([l1, l2 ** 0.5, linf], dtype=np.float64)