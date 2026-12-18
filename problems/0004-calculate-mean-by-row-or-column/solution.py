def calculate_matrix_mean(matrix: list[list[float]], mode: str) -> list[float]:

    row = len(matrix)
    col = len(matrix[0])

    sample = matrix

    means = []

    if mode == "column":
       for i in range(1,row):
          for j in range(col):
            sample[i][j] += sample[i-1][j]

       for k in range(col):
          ans = sample[row - 1][k] / row
          means.append(ans)
    else:
        for i in range(row):
          for j in range(1,col):
            sample[i][j] += sample[i][j-1] 

        for k in range(row):
          ans = sample[k][col-1] / col
          means.append(ans)

        


    return means