class Solution:
    def isValid(self, s: str) -> bool:
        start = 0
        end = len(s)-1

        hm = {')': '(', ']': '[', '}': '{'}
        stack = []

        for i in range(len(s)):
            if s[i] == '(' or s[i] == '[' or s[i] == '{':
                stack.append(s[i])
            else:
                if stack:
                    if stack[-1] == '(' and s[i] != ')':
                        return False
                    elif stack[-1] == '[' and s[i] != ']':
                        return False
                    elif stack[-1] == '{' and s[i] != '}':
                        return False
                    if stack:
                        stack.pop()
                else:
                    return False
        return not stack