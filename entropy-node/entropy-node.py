import numpy as np

def entropy_node(y: list[int]) -> float:
    """
    Returns the Shannon entropy as a Python float.
    """
    # Write code here
    entropy=0
    total=len(y)
    for label in set(y):
        count=y.count(label)
        if count>0:
            p=count/total
            entropy+=p*np.log2(p)

    return float(-entropy)