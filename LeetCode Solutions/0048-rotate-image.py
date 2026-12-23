# 48. Rotate Image (Medium)
# https://leetcode.com/problems/rotate-image/

class Solution:
    def rotate(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
           #0 1 2        #0 1 2 
        # 0[1 2 3]      0[7 4 1]
        # 1[4 5 6]      1[8 5 2]
        # 2[7 8 9]      2[9 6 3]

        #transpose
        #   0 1 2
        #0 [1 4 7]
        #1 [2 5 8]
        #2 [3 6 9]

        #swap rows and cols

        n = len(matrix)

        for r in range(n):
            for c in range(r+1,n):
                temp = matrix[r][c]
                matrix[r][c] = matrix[c][r]
                matrix[c][r] = temp
                #   0 1 2
        #0 [1 4 7]
        #1 [2 5 8]
        #2 [3 6 9]
        for r in range(n):
            low = 0
            high = n - 1
            while low < high:
                temp = matrix[r][low]
                matrix[r][low] = matrix[r][high]
                matrix[r][high] = temp
                high -= 1
                low += 1
