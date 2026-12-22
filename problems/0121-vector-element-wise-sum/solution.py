def vector_sum(a: list[int|float], b: list[int|float]) -> list[int|float]:
    
    if(len(a) != len(b)):
        return -1
    
    ans = []
    n = len(a)

    for i in range(n):
        sum = a[i] + b[i]
        ans.append(sum)

    return ans