class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []
        temp = []
        visited = [False] * len(nums)
        self.backtrack(nums, res, temp, visited)
        return res

    def backtrack(self, nums, res, temp, visited):
        if len(temp) == len(nums):
            res.append(list(temp))
            return

        for i in range(len(nums)):
            if visited[i]:
                continue
            temp.append(nums[i])
            visited[i] = True
            self.backtrack(nums, res, temp, visited)
            temp.pop()
            visited[i] = False
