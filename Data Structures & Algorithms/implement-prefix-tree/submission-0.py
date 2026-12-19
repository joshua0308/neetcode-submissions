class PrefixTree:

    def __init__(self):
        # empty root node
        self.trie = Trie()
        

    def insert(self, word: str) -> None:
        # if word is empty, return
        # dog

        cur = self.trie
        for w in word:
            if w in cur.children:
                cur = cur.children[w]
            else:
                cur.children[w] = Trie()
                cur = cur.children[w]

        cur.last = True




    def search(self, word: str) -> bool:
        cur = self.trie
        for w in word:
            if w in cur.children:
                cur = cur.children[w]
            else:
                return False
        
        return cur.last

        

    def startsWith(self, prefix: str) -> bool:
        cur = self.trie
        for w in prefix:
            if w in cur.children:
                print('true: w', w, cur.children)
                cur = cur.children[w]
            else:
                print('false: w', w, cur.children)
                return False
                
        return True
        
class Trie:
    def __init__(self, last=False):
        self.last = last
        self.children = {}