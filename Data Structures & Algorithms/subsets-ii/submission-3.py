class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        #base case
        hs = set()
        temp = []
        start = 0
        self.backtrack(nums, hs, temp, start)
        return [list(t) for t in hs]

    def backtrack(self, nums, hs, temp, start):
        for i in range(start, len(nums)):
            temp.append(nums[i])
            self.backtrack(nums, hs, temp, i+1)
            temp.pop()
        hs.add(tuple(temp))