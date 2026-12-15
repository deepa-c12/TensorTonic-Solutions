import numpy as np

def matrix_trace(A: list) -> float:
    """
    Returns the trace as a float.
    """
    # Write code here
    A=np.array(A)
    b=0
    rows=A.shape[0]
    for i in range(rows):
        b=b+A[i][i]
    return b