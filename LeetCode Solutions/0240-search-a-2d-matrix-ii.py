# 240. Search a 2D Matrix II (Medium)
# https://leetcode.com/problems/search-a-2d-matrix-ii/

class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        #[3, 6, 9]
        #[10,13,14]
        #[18,21,23]
        # 0 1 2 3   4   5 6 7 8  9   10 11 12  13 14
        #[1,4,7,11,15 | 2,5,8,12,19 | 3, 6, 9, 16,22]
        rows = len(matrix)
        cols = len(matrix[0])
        row = rows - 1
        col = 0

        while col < cols and row >= 0: 
            if matrix[row][col] > target:
                row -= 1
            elif matrix[row][col] < target:
                col += 1
            else:
                return True
        return False
