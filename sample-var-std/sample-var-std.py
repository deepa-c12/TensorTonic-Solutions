import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    x_bar=sum(x)/len(x)
    square=0
    sample_var=0
    for i in range(len(x)):
        square=square+(x[i]-x_bar)**2

    sample_var=square/(len(x)-1)
    std=np.sqrt(sample_var)
    return{
        "variance":float(sample_var),
        "standard_deviation":float(std)
    }