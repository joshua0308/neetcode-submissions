class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        # ["z","o"]
        # z > o

        # ["hrn","hrf","er","enn","rfnn"]
        # n > f
        # h > e
        # r > n
        # e > r
        # If the order is invalid, return an empty string
        # If there are multiple valid order of letters, return any of them.
        #  h > e > r > n > f
        #     
        # topological sort

        # iterate over words
        # create an adj list
        # topological sort
        # adj_list = {}
        adj_list = {c: set() for w in words for c in w}
        for i in range(len(words) - 1):
            word1, word2 = words[i], words[i+1]
            min_len = min(len(word1), len(word2))

            if word1[:min_len] == word2[:min_len] and word1 > word2:
                return ''

            for j in range(min_len):
                char1 = word1[j]
                char2 = word2[j]

                if char1 != char2:
                    # if adj_list.get(char1) is None:
                    #     adj_list[char1] = []
                    # if adj_list.get(char2) is None:
                    #     adj_list[char2] = []
                    adj_list[char1].add(char2)
                    break
        
        # if key exists, it means it visited
        # the boolean value tells whether its a cycle or not
        # so the visit set serves two functions
        visit = {}
        res = []

        def dfs(node):
            if node in visit:
                # we visited node, and we know if node is a cycle or not
                # by the value that we saved in the map
                # return visit[node]
                return visit[node]
            
            # visit.add(node)
            visit[node] = True

            neis = adj_list[node]
            for nei in neis:
                if dfs(nei):
                    return True
            
            res.append(node)
            # visit.remove(node)
            visit[node] = False
            # return False

        for key in adj_list:
            print('adj_list', adj_list)
            print('key', key)
            if dfs(key):
                return ''
        
        res.reverse()
        return "".join(res)




