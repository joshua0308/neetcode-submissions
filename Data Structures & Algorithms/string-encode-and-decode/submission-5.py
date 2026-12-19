class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""

        for str in strs:
            res += f"{len(str)}#{str}"
        
        return res

    def decode(self, s: str) -> List[str]:
        arr = []

        i = 0
        while i < len(s):
            s_len_str = ""
            while s[i] != '#':
                s_len_str += s[i]
                i += 1
            
            s_len = int(s_len_str)

            i += 1
            # word = ""
            # for idx in range(i+1, i+1+s_len):
            #     word += s[idx]
            word = s[i:i+s_len]
            arr.append(word)
            i += s_len
        
        return arr
                

