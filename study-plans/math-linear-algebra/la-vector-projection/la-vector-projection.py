import numpy as np

def vector_projection(u: list, v: list) -> np.ndarray:
    a=np.asarray(u,dtype=np.float64)
    b=np.asarray(v,dtype=np.float64)
    return (np.dot(a,b)/np.dot(b,b))*b