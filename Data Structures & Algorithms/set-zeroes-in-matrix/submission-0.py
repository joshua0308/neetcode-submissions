class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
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
        