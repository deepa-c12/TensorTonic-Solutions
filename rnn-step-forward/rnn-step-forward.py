import numpy as np
def tanh(x):
    x=np.array(x)
    return (np.exp(x)-np.exp(-x))/(np.exp(x)+np.exp(-x))

def rnn_step_forward(x_t: list, h_prev: list, Wx: list, Wh: list, b: list) -> np.ndarray:
    """
    Returns a NumPy array with shape (H,).
    """
    # Write code here
    a_t=np.dot(x_t,Wx)+np.dot(h_prev,Wh)+b
    h_t=tanh(a_t)
    return h_t