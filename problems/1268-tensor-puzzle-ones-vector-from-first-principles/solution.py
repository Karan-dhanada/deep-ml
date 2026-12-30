import numpy as np

def ones(n: int) -> np.ndarray:
    
    ones = np.arange(n)

    for i in range(len(ones)):
        ones[i] = float(1)

    return ones
