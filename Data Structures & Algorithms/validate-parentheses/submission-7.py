class Solution:
    def isValid(self, s: str) -> bool:
        opposite = {"(": ")", "{": "}", "[": "]"}
        stack = []

        if len(s)%2 == 1: return False
        
        for char in s:
            if char in opposite:
                stack.append(char)
                continue
            if len(stack) == 0: return False
            top = stack.pop()
            if top == None or opposite[top] != char:
                return False
        return not stack