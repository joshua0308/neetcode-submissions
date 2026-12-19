class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # what we know?
        if len(wordDict) == 1 and wordDict[0] != s:
            return False

        # neetcode
        # iterate over str
        # whenever substr is in wordDict
        # n
        # ne
        # nee
        # neet
        # either break or continue
        # option 1: neetc
        # option 2: c
        # split when substr is in dict

        # catsincars
        # c
        # ca
        # cat
        # [cat]s and cats
        # si
        # sin
        # [sin]c and sinc
        cache = {}
        word_map = { w: True for w in wordDict }
        def dfs(word):
            if word in cache:
                return cache[word]
                
            sub = ''
            for i in range(len(word)):
                sub += word[i]
                if sub in word_map:
                    if dfs(word[i+1:]):
                        return True
            cache[word] = sub in word_map
            return cache[word]

        return dfs(s)