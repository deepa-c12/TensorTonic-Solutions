import numpy as np

def cosine_similarity(a: list, b: list) -> float:
    """
    Returns the cosine similarity as a Python float.
    """
    # Write code here
    dot=0
    for i in range(len(a)):
        dot=dot+a[i]*b[i]
    a_square=0
    for i in range(len(a)):
        a_square=a_square+a[i]*a[i]
    b_square=0
    for i in range(len(b)):
        b_square=b_square+b[i]*b[i]
    if a_square==0 or b_square==0:
        return 0.0
    return float(dot/(np.sqrt(a_square)*np.sqrt(b_square)))