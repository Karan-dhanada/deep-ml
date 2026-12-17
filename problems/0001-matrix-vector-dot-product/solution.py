def matrix_dot_vector(a: list[list[int|float]], b: list[int|float]) -> list[int|float]:
    
    if(len(a[0]) != len(b)):
        return -1
        
    ans = []

    for i in range(len(a)):
        val = 0
        for j in range(len(b)):
            val += (a[i][j] * b[j])
        
        ans.append(val)

    
    return ans
        







