import numpy as np

def outer(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    
    ans = []

    for x in a:
        result = x * b 
        ans.append(list(result))
    
    return ans