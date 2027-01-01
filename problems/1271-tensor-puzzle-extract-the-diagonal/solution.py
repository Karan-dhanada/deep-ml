import numpy as np

def diag(A: np.ndarray) -> np.ndarray:
    
    n = min(A.shape[0] , A.shape[1])

    ans = np.empty(n,dtype=A.dtype)

    for i in range(n):
        ans[i] = A[i][i]
    
    return ans
