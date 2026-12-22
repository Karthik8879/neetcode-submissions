class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        #base case
        res = []
        temp = []
        start = 0
        self.backtrack(nums, res, temp, start)
        return res

    def backtrack(self, nums, res, temp, start):
        for i in range(start, len(nums)):
            temp.append(nums[i])
            self.backtrack(nums, res, temp, i+1)
            temp.pop()
        res.append(list(temp))