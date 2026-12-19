class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        dp = [False] * (len(s) + 1)
        dp[len(s)] = True

        # time: len(s)
        for i in range(len(s)-1, -1, -1):
            # time: len(worddict)
            for word in wordDict:
                # time: len(s)
                if (i+len(word)) <= len(s) and s[i:i+len(word)] == word and dp[i+len(word)]:
                    dp[i] = True
                    break

        return dp[0]
        # n^2 * m

    def wordBreakDfsCache(self, s: str, wordDict: List[str]) -> bool:
        cache = {}
        def dfs(i):
            if i == len(s):
                return True

            if i in cache:
                return cache[i]
            # iterate over word dict
            # see if it matches s starting from i
            # if match, recurse with incrementing i
            for word in wordDict:
                if (i+len(word)) <= len(s) and s[i:i+len(word)] == word:
                    if dfs(i+len(word)):
                        cache[i+len(word)] = True
                        return True
            
            cache[i] = False
            return False
        
        return dfs(0)

    def wordBreakFirstApproach(self, s: str, wordDict: List[str]) -> bool:
        if len(wordDict) == 1 and wordDict[0] != s:
            return False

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