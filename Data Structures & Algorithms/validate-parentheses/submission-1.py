class Solution:
    def isValid(self, s: str) -> bool:
        # s.length is at least 1
        # what are the parenthesis that will be in the input string?
        # () [] {}
        # push every open bracket to stack
        # if close bracket, pop from stack and compare if it matches
        # if it matches, continue
        # else, return false
        # after loop ends, if stack is not empty, return false
        # time: linear
        # space: linear
        stack = []
        paren_map = {
            "(": ")",
            "[": "]",
            "{": "}"
        }
        for paren in s:
            if paren in paren_map:
                stack.append(paren)
            else:
                if not stack:
                    return False
                open = stack.pop()
                if paren != paren_map[open]:
                    return False
        
        return len(stack) == 0