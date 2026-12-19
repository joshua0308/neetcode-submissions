class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # edge case
        if len(t) > len(s):
            return ""

        t_map = {}
        s_map = {}
        for char in t:
            t_map[char] = t_map.get(char, 0) + 1
            s_map[char] = 0
        
        want = len(t_map)
        have = 0
        left = 0
        res = s + t
        min_left = 0
        min_right = math.inf

        for right in range(len(s)):
            # increment right
            if s[right] in s_map:
                s_map[s[right]] += 1
                if s_map[s[right]] == t_map[s[right]]:
                    have += 1
            
            # if want == have, increment left
            print('want', want, 'have', have)
            while want == have:
                if (right - left + 1) < (min_right - min_left + 1):
                    min_right = right
                    min_left = left
                if s[left] in s_map:
                    s_map[s[left]] -= 1
                    if s_map[s[left]] < t_map[s[left]]:
                        have -= 1
                left += 1
        
        if min_right == math.inf:
            return ""

        return s[min_left:min_right+1]
        # time: len(s) + len(t)
        # space: len(t)

        