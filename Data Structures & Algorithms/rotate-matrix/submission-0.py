class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        m = len(matrix[0])

        temp = [[0 for _ in range(m)] for _ in range(n)]

        # Transpose
        for i in range(n):
            for j in range(m):
                temp[j][i] = matrix[i][j]
        
        # Reverse
        for i in range(n):
            for j in range(m):
                matrix[i][j] = temp[i][m-1-j]