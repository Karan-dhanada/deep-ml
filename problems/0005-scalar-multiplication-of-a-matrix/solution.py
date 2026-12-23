def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    
    ans = matrix
    m = len(ans)
    n = len(ans[0])

    for i in range(m):
        for j in range(n):
            ans[i][j] = (scalar * matrix[i][j])

    
    return ans