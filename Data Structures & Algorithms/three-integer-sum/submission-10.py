class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        hs = set()
        nums.sort()
        for i in range(len(nums)):
            start = i+1
            end = len(nums)-1
            while start < end:
                sums = nums[i] + nums[start] + nums[end]
                if sums == 0:
                    hs.add(tuple([nums[i], nums[start], nums[end]]))
                    start += 1
                    end -= 1
                elif sums < 0:
                    start += 1
                else:
                    end -= 1
        res = []
        for ele in hs:
            res.append(list(ele))
        return res