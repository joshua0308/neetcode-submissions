class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # iterate over grid
        # if letter starts with word[0], traverse
        row_len = len(board)
        col_len = len(board[0])

        # arg: i, j, char to look for
        def dfs(row, col, idx, visit):
            if idx >= len(word):
                return False
            if row >= row_len or row < 0:
                return False
            if col >= col_len or col < 0:
                return False
            if board[row][col] != word[idx]:
                return False
            if (row, col) in visit:
                return False
            if idx == len(word) - 1:
                return True

            visit.add((row, col))

            down = dfs(row-1,col,idx+1,visit)
            up = dfs(row+1,col,idx+1,visit)
            right = dfs(row,col+1,idx+1,visit)
            left = dfs(row,col-1,idx+1,visit)

            visit.remove((row, col))

            return down or up or right or left
            # if row > num rows or less than 0: return
            # if col > num cols or less than 0: return
            # if board[row][col] !== word[idx]: return
            
            # if idx == len(word) - 1: return True

            # dfs left, right, up, down

        # traverse func
        for i in range(row_len):
            for j in range(col_len):
                found = dfs(i, j, 0, set())
                if found:
                    return True

        return False
        # time: n*m*4^len(word)
        # space: len(word)
        
        