def transpose_matrix(a: list[list[int|float]]) -> list[list[int|float]]:
    
    m = len(a)
    n = len(a[0])

    arr = [[0 for j in range(m)] for i in range(n)]

    for i in range(n):
        for j in range(m):
            arr[i][j] = a[j][i]

    return arr