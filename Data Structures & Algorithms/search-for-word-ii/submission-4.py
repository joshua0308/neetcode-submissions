class Trie:
    def __init__(self):
        self.children = {}
        self.word = False


class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        # create trie with words > num of letters in all words
        # iterate over board > m*n
        # for each word, if in trie, traverse > 4^longest word

        trie = Trie()
        for word in words:
            cur = trie
            for w in word:
                if w not in cur.children:
                    cur.children[w] = Trie()
                cur = cur.children[w]
            
            cur.word = True

        row_len = len(board)
        col_len = len(board[0])
        res = set()

        for i in range(row_len):
            for j in range(col_len):
                if board[i][j] in trie.children:
                    self.search_trie(trie.children[board[i][j]], board, i, j, res, board[i][j], set())
        
        return list(res)

    def search_trie(self, trie, board, i, j, res, word, visit):
        # print('word', word)
        # if i j are out of border, return
        if i < 0 or j < 0 or i >= len(board) or j >= len(board[0]):
            return
        
        if (i,j) in visit:
            return

        if trie.word:
            res.add(word)
        
        visit.add((i,j))
        neis = [(i+1,j),(i-1,j),(i,j+1),(i,j-1)]
        for nei in neis:
            row, col = nei
            if row < 0 or col < 0 or row == len(board) or col == len(board[0]):
                continue

            w = board[row][col]
            if w in trie.children:
                self.search_trie(trie.children[w], board, row, col, res, word+w, visit)
        
        visit.remove((i,j))

    def findWordsBruteForce(self, board: List[List[str]], words: List[str]) -> List[str]:
        # iterate over board
        # find words
        row_len = len(board)
        col_len = len(board[0])
        res = []

        for i in range(row_len):
            for j in range(col_len):
                c = board[i][j]
                # for every word in words
                # if it starts with the same character
                # search
                for word in words:
                    if c == word[0]:
                        if self.dfs(board, i, j, word, set()):
                            # words.remove(word)
                            res.append(word)
                        # search
                        # if found, remove word from words and push to res
        
        return res
        # time: for each word, m*n*4^len(word)*len(words)
        
    def dfs(self, board, i, j, word, visit):
        # print('word', word)

        # base case
        # if visited, return false
        if (i,j) in visit:
            return False
        # if i or j are out of bounds, return false
        if i < 0 or j < 0 or i >= len(board) or j >= len(board[0]):
            return False
        # if board[i][j] != word[0], return false
        if board[i][j] != word[0]:
            return False
        # if board[i][j] == word[0] and len(word) == 1, return true
        if board[i][j] == word[0] and len(word) == 1:
            return True

        visit.add((i,j))
        neis = [(i+1,j),(i-1,j),(i,j+1),(i,j-1)]
        for nei in neis:
            row, col = nei
            if self.dfs(board, row, col, word[1:], visit):
                return True
        # add i and j to visit set
        # visit neighbors
        # remove from visit
        visit.remove((i,j))

        return False