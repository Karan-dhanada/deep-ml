import numpy as np

def compute_norm(arr: np.ndarray, norm_type: str) -> float:
    
    if norm_type not in ["l1", "l2", "linf", "frobenius"]:
        raise ValueError("Invalid norm type")

    if (norm_type == "frobenius") and (arr.ndim != 2):
        raise ValueError("Frobenius norm requires a 2D array")
    

    nums = arr.reshape(-1)
    

    if (norm_type == "l1"):
        ans = 0.0
        for k in nums:
            ans += (abs(k))
        return ans

    elif (norm_type == "linf"):
        ans = float('-inf')
        for k in nums:
            ans = max(ans,float(abs(k)))
        return ans
    else:
        result = np.square(nums)
        value = 0.0

        for m in result:
            value += m
        
        return float(np.sqrt(value))



