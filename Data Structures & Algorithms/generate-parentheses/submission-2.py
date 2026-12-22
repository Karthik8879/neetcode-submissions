class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []
        temp = []
        openCnt = 0
        closeCnt = 0

        self.backtrack(n, openCnt, closeCnt, temp, res)
        return res

    def backtrack(self, n, openCnt, closeCnt, temp, res):
        # Base case
        if len(temp) == n * 2:
            res.append("".join(temp))
            return

        chars = ['(', ')']

        for ch in chars:
            if ch == '(' and openCnt < n:
                temp.append(ch)
                self.backtrack(n, openCnt+1, closeCnt, temp, res)
                temp.pop()

            elif ch == ')' and closeCnt < openCnt:
                temp.append(ch)
                self.backtrack(n, openCnt, closeCnt+1, temp, res)
                temp.pop()