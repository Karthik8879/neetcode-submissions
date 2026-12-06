class Solution:

    class Custom:
        def __init__(self, value: int, idx: int) -> int:
            self.value = value
            self.idx = idx

    def largestRectangleArea(self, heights: List[int]) -> int:
        nextSmallerEle = [len(heights)] * len(heights)
        prevSmallerEle = [-1] * len(heights)

        nextStack = []
        prevStack = []

        for i in range(len(heights)):
            while nextStack and heights[i] < heights[nextStack[-1]]:
                poppedIdx = nextStack.pop()
                nextSmallerEle[poppedIdx] = i
            nextStack.append(i)
        
        for i in range(len(heights)-1, -1, -1):
            while prevStack and heights[i] < heights[prevStack[-1]]:
                poppedIdx = prevStack.pop()
                prevSmallerEle[poppedIdx] = i
            prevStack.append(i)
        
        maxArea = 0
        for i in range(len(heights)):
            width = nextSmallerEle[i] - prevSmallerEle[i] - 1
            area = width * heights[i]
            maxArea = max(maxArea, area)
        
        return maxArea
