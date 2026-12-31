import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    a = np.array(a, dtype= float)
    b = np.array(b, dtype= float)
    na = np.linalg.norm(a)
    nb = np.linalg.norm(b)
    if (na == 0 or nb == 0):
        return 0.0
    ans = np.dot(a,b)/(na * nb)
    return float(ans)