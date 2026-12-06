class Solution:
    def trap(self, height: List[int]) -> int:
        start = 0
        end = len(height)-1
        water = 0
        maxStart = 0
        maxEnd = 0

        while start < end:
            if height[start] <= height[end]:
                if height[start] >= maxStart:
                    maxStart = height[start]
                else:
                    water += maxStart - height[start]
                start += 1
            else:
                if height[end] >= maxEnd:
                    maxEnd = height[end]
                else:
                    water += maxEnd - height[end]
                end -= 1
        return water