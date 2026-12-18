import numpy as np

def reshape_matrix(a: list[list[int|float]], new_shape: tuple[int, int]) -> list[list[int|float]]:
    
    newRow = new_shape[0]
    newCol = new_shape[1]

    reshaped_matrix = [[0 for j in range(newCol)] for i in range(newRow)]

    sample = []

    m = len(a)
    n = len(a[0])

    for i in range(m):
        for j in range(n):
            sample.append(a[i][j])

    if (m * n) != (newRow * newCol):
        return []
    
    ptr = 0

    for i in range(newRow):
        for j in range(newCol):
            reshaped_matrix[i][j] = sample[ptr]
            ptr += 1

    

    return reshaped_matrix