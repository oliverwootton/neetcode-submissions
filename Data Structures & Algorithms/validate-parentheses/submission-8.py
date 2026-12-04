class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        
        for i, char in enumerate(s):
            if char in ['(', '[', '{']:
                stack.append(char)
            elif char == ')':
                if not stack or stack[-1] != '(':
                    return False
                stack.pop()
            elif char == ']':
                if not stack or stack[-1] != '[':
                    return False
                stack.pop()
            elif char == '}':
                if not stack or stack[-1] != '{':
                    return False
                stack.pop()

        return not stack