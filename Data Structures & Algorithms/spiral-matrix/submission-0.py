class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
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
            print(r,c)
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
        