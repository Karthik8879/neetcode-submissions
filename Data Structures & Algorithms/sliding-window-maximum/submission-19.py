from collections import deque
class Solution:
    class Custom:
        def __init__(self, idx: int, val: int):
            self.idx = idx
            self.val = val

    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        res = []
        dq = deque()

        for i in range(len(nums)):
            # Remove expired candidate from the front
            if dq and dq[0].idx <= i-k:
                dq.popleft()
            # Maintain non-increasing values
            while dq and nums[i] > dq[-1].val:
                dq.pop()
            # populate the dq
            dq.append(self.Custom(i, nums[i]))
            if i >= k-1:
                res.append(dq[0].val)
        return res