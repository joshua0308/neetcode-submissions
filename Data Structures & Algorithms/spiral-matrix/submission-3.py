
"""
record layer by layer
res = []

start from outer most layer
then do the second outer most layer
until you get to the center

1st layer starts from 0,0
row_count = 3
col_count = 3

2nd layer starts from 1,1
row_count = 1
col_count = 1

how many layers do we have?
min(row_count, col_count) - 1
edge case: if row_count and col_count = 1, return [matrix[0][0]]

algo for traveling around the layer
go right: 
row: start_row
col: start_col, col_count - 1

go down:
row: start_row + 1, row_count - 1
col: col_count - 1

go left:
row: row_count - 1
col: col_count - 2, col_start

go up
row: row_count - 2, row_start - 1
col: start_col

[1, 2, 3, 4]
[5, 6, 7, 8]
[9,10,11,12

if start_row + 1 == row_count, then don't go left
if start_col + 1 == col_count, don't go up

[[1,2,3,4,5,6,7,8,9,10]
[11,12,13,14,15,16,17,18,19,20]]
"""

class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        res = []
        row_count = len(matrix)
        col_count = len(matrix[0])
        # add_one = min(row_count, col_count) % 2 == 1
        layer_count = min(row_count, col_count) // 2 + min(row_count, col_count) % 2

        def go_around(start_row, start_col, row_count, col_count):
            # print('start_row, start_col, row_count, col_count', start_row, start_col, row_count, col_count)
            # algo for traveling around the layer
            # go right: 
            # row: start_row
            # col: start_col, col_count - 1
            for i in range(start_col, col_count):
                res.append(matrix[start_row][i])

            # go down:
            # row: start_row + 1, row_count - 1
            # col: col_count - 1
            for i in range(start_row + 1, row_count):
                res.append(matrix[i][col_count - 1])


            # go left:
            # row: row_count - 1
            # col: col_count - 2, col_start
            if start_row + 1 == row_count or start_col + 1 == col_count:
                return

            # if start_row + 1 != row_count:
            for i in range(col_count - 2, start_col - 1, -1):
                res.append(matrix[row_count-1][i])

            # go up
            # row: row_count - 2, row_start + 1
            # col: start_col
            # if start_col + 1 != col_count:
            for i in range(row_count - 2, start_row, -1):
                print('up', start_row, start_col, matrix[i][start_col])
                res.append(matrix[i][start_col])


        for i in range(layer_count):
            print('layer',i)
            go_around(i, i, row_count, col_count)
            row_count -= 1
            col_count -= 1

        return res





    def spiralOrderFirstAttempt(self, matrix: List[List[int]]) -> List[int]:
        if not matrix:
            return []

        col_len = len(matrix[0])
        row_len = len(matrix)

        left_border = -1
        top_border = -1
        right_border = col_len
        bottom_border = row_len

        # when do we stop?
        # if the next move is a border

        r = 0
        c = 0
        diff = (0,1)
        res = []

        # while top_border < r < bottom_border and left_border < c < right_border:
        while len(res) < col_len*row_len:
            # print(r,c)
            res.append(matrix[r][c])

            if r - 1 == top_border and c + 1 == right_border and diff == (0,1):
                diff = (1,0)
                top_border += 1
            elif r + 1 == bottom_border and c + 1 == right_border and diff == (1,0):
                diff = (0,-1)
                right_border -= 1
            elif r + 1 == bottom_border and c - 1 == left_border and diff == (0,-1):
                diff = (-1,0)
                bottom_border -= 1
            elif r - 1 == top_border and c - 1 == left_border and diff == (-1,0):
                diff = (0,1)
                left_border += 1

            r += diff[0]
            c += diff[1]

        return res
        # time: m*n
        # space: constant
"""
[1,2]
[3,4]

0,0+(0,1)
0,1+(1,0)
1,1-(0,1)
1,0

if we hit right border, move down
if we hit bottom border, move left
if we hit left border, move up
if we hit top border, move right

borders decrement every time we hit
if we hit right border, top border should increment
if we hit bottom border, right border should decrement
if we hit left border, bottom border should decrement
if we hit top broder, left border should increment

col_len = len(matrix[0])
row_len = len(matrix)

left_border = -1
top_border = -1
right_border = col_len
bottom_border = row_len



# when do we stop?
# if the next move is a border

r = 0
c = 0
diff = [0,1]

while top_border < r < bottom_border and left_border < c < right_border:
    res.append(matrix[r][c])
    r += diff[0]
    c += diff[1]




[[1,2,3]
[4,5,6]
[7,8,9]]

0,0
0,1
0,2
1,2
2,2
2,1
2,0
1,0
1,1

"""
        