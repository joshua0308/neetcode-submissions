class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        totalRows = len(matrix)
        totalCols = len(matrix[0])
        r = math.ceil(totalRows / 2)
        print('r', r)
        startCol = 0
        for row in range(r):
            for col in range(startCol, totalCols - 1 - startCol):
                # if row != col:
                #     continue
                # do the swap
                print(row, col)
                count = 0
                curRow = row
                curCol = col
                prevTmp = matrix[curRow][curCol]

                while count < 4:
                    # newRow = oldCol
                    # newCol = rowCount - oldRow - 1
                    newRow = curCol
                    newCol = totalRows - curRow - 1
                    tmp = matrix[newRow][newCol]
                    matrix[newRow][newCol] = prevTmp
                    curRow = newRow
                    curCol = newCol
                    prevTmp = tmp
                    count += 1

                cell = matrix[row][col]

            startCol += 1

        



"""
equation
newRow = rowCount - oldRow - 1
newCol = oldRow
"""

"""
swap each layer one at a time
carry the number forward

[15,13,2,5]
[14,6,3,1]
[12,8,4,9]
[16,7,10,11]

totalRows
totalCols

startCol = 0
for row in totalRows:
    for col in range(startCol, totalCols / 2):
        # do the swap
        cell = matrix[row][col]

    startCol += 1


"""


"""
[1,2,3],
[4,5,6],
[7,8,9]

row 3
col 3

newRow = oldCol
newCol = rowCount - oldRow - 1

0,0 > 0,2
0,1 > 1,2
0,2 > 2,2

1,0 > 0,1
1,1 > 1,1
1,2 > 2,1

2,0 > 0,0
2,1 > 1,0
2,2 > 2,0

but this solution would require us to create a new matrix
"""