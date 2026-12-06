class Solution:

    class Custom:
        def __init__(self, value: int, idx: int):
            self.value = value
            self.idx = idx

    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []
        for i in range(len(temperatures)):
            while stack and stack[-1].value < temperatures[i]:
                custom = stack.pop()
                res[custom.idx] = i - custom.idx
            stack.append(self.Custom(temperatures[i], i))
        return res