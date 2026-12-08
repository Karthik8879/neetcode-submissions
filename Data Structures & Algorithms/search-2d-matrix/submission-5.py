class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        n = len(matrix)
        m = len(matrix[0])
        start, end = 0, n*m-1
        while start <= end:
            midIdx = start + (end - start) // 2
            mid = matrix[midIdx // m][midIdx % m]
            print(mid)
            if mid == target:
                return True
            elif mid < target:
                start = midIdx+1
            else:
                end = midIdx-1
        return False