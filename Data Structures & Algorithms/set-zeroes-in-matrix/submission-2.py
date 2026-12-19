class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        # use first row as marker for cols
        # use first col as marker for rows
        is_first_row_zero = False
        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                if matrix[i][j] == 0:
                    # mark the first row 0
                    matrix[0][j] = 0
                    # mark the first col 0
                    if i == 0:
                        is_first_row_zero = True
                    else:
                        matrix[i][0] = 0

        print(matrix)
        # work on all cells except for first row and first col
        for i in range(1, len(matrix)):
            for j in range(1, len(matrix[0])):
                if matrix[i][0] == 0 or matrix[0][j] == 0:
                    matrix[i][j] = 0

        if matrix[0][0] == 0:
            for i in range(len(matrix)):
                matrix[i][0] = 0
        
        if is_first_row_zero:
            for j in range(len(matrix[0])):
                matrix[0][j] = 0

    # [0,1]
    # [1,1]

# [1,2,3]
# [4,0,5]
# [6,7,8]

    def setZeroesFirstTry(self, matrix: List[List[int]]) -> None:
        rows = []
        cols = []

        for r in range(len(matrix)):
            for c in range(len(matrix[0])):
                if matrix[r][c] == 0:
                    rows.append(r)
                    cols.append(c)
        
        print(rows,cols)
        for r in range(len(matrix)):
            for c in cols:
                matrix[r][c] = 0
        
        for c in range(len(matrix[0])):
            for r in rows:
                matrix[r][c] = 0
"""
  [0,1],
  [1,0]

row 0, 1
col 0, 1

for each row,
    convert col to 0

for each col,
    convert row to 0
"""
        