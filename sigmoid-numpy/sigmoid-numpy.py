import numpy as np

def sigmoid(x: list | float) -> np.ndarray | float:
    """
    Returns the sigmoid value for a scalar or each element of a list.
    """
    # Write code here
    if isinstance(x, float):
        return 1/(1+exp(-x))
    else:
        x_arr = np.array(x)
        return 1/(1+np.exp(-x_arr))