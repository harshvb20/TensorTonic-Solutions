import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    a1=np.array(a)
    a2=np.array(b)
    if np.dot(a,a)==0 or np.dot(b,b)==0: return 0.0
    return np.dot(a,b)/(np.sqrt(np.dot(a,a)*np.dot(b,b)))