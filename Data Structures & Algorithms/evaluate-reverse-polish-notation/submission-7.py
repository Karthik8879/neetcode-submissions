class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        hs = set()

        hs.add('+')
        hs.add('-')
        hs.add('*')
        hs.add('/')

        stack = []
        for i in range(len(tokens)):
            if tokens[i] not in hs:
                stack.append(int(tokens[i]))
            else:
                if len(stack) >= 2:
                    first = stack.pop()
                    second = stack.pop()
                    ans = self.helper(first, second, tokens[i])
                    stack.append(ans)
        if stack:
            return stack[-1]
        else:
            return 0

    def helper(self, first: int, second: int, operator: str) -> int:
        if operator == '+':
            return second + first
        elif operator == '-':
            return second - first
        elif operator == '*':
            return second * first
        elif operator == '/':
            return int(second / first)