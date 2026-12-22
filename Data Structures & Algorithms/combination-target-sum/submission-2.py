class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        temp = []
        start = 0
        sum = 0
        self.backtrack(nums, res, temp, start, sum, target)
        return res
    
    def backtrack(self, nums, res, temp, start, sum, target):
        if sum == target:
            res.append(list(temp))
            return
        
        if start == len(nums):
            return
        
        if sum > target:
            return
        
        for i in range(start, len(nums)):
            temp.append(nums[i])
            sum += nums[i]
            self.backtrack(nums, res, temp, i, sum, target)
            sum -= nums[i]
            temp.pop()
        