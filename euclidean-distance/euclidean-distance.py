import numpy as np

def euclidean_distance(x: list, y: list) -> float:
    a=np.array(x)
    b=np.array(y)

    return np.sqrt(np.dot(a-b,a-b))