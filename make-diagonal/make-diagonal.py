import numpy as np

def make_diagonal(v: list) -> np.ndarray:
    """
    Returns a NumPy array with shape (N, N).
    """
    # Write code here
    n=len(v)
    matrix=np.zeros((n,n),dtype=np.result_type(*v))
    for i in range(n):
        matrix[i][i]=v[i]
    return matrix