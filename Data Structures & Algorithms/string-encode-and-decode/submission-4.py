class Solution:

    def encode(self, strs: List[str]) -> str:
        res = ""
        # for each str
        # prefix with len#
        for str in strs:
            res += f"{len(str)}#{str}"
        
        print(res)
        return res

    def decode(self, s: str) -> List[str]:
        arr = []

        i = 0
        while i < len(s):
            s_len_str = ""
            while s[i] != '#':
                s_len_str += s[i]
                i += 1
            
            print(s_len_str)
            s_len = int(s_len_str)

            word = ""
            for idx in range(i+1, i+1+s_len):
                word += s[idx]
            
            arr.append(word)
            i += 1 + s_len
        
        return arr
                

