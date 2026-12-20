class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        n = len(matrix)
        m = len(matrix[0])

        # Transpose
        for i in range(n):
            for j in range(i+1, m):
                temp = matrix[i][j]
                matrix[i][j] = matrix[j][i]
                matrix[j][i] = temp
        
        # Reverse
        for i in range(n):
            for j in range(m//2):
                temp = matrix[i][j]
                matrix[i][j] = matrix[i][m-1-j]
                matrix[i][m-1-j] = temp 