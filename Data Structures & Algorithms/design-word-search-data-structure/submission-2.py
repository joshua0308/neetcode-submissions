class WordDictionary:

    def __init__(self):
        self.trie = Trie()
        

    def addWord(self, word: str) -> None:
        cur = self.trie
        for w in word:
            if w not in cur.children:
                cur.children[w] = Trie()
            cur = cur.children[w]
        
        cur.last = True
        # time: len(word)
        # space: len(word)


    def search(self, word: str) -> bool:
        return self.dfs(word, self.trie, 0)
        # time: n^len(word)
        # space: len(word)

    def dfs(self, word, trie, idx):
        if idx == len(word):
            return trie.last

        w = word[idx]
        # handle case where w exists
        if w in trie.children:
            return self.dfs(word, trie.children[w], idx+1)
        # handle . case
        if w == '.':
            # iterate over children
            # if return val is true, return
            # else keep iterating
            for c in trie.children.values():
                if self.dfs(word, c, idx+1):
                    return True
        
        return False


        
class Trie:
    def __init__(self):
        self.children = {}
        self.last = False