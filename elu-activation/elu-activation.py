import math
import numpy as np

def elu(x: list, alpha: float = 1.0) -> list:
    """
    Returns ELU applied elementwise to the input values.
    """
    # Write code here
    x=np.array(x)
    return np.where(x>0 , x , -alpha*abs(np.exp(x)-1))