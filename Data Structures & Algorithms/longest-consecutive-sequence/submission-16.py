class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        maxCnt = 0
        hs = set()
        for i in range(len(nums)):
            hs.add(nums[i])
        for i in range(len(nums)):
            ele = nums[i]
            if ele-1 in hs:
                continue
            else:
                cnt = 1
                while ele+1 in hs:
                    cnt += 1;
                    ele += 1;
            maxCnt = max(maxCnt, cnt)
        return maxCnt