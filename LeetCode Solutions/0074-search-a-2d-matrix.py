# 74. Search a 2D Matrix (Medium)
# https://leetcode.com/problems/search-a-2d-matrix/

class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:

        #0 1 2 3    4  5  6  7     8  9  10  11
        #1 3 5 7    10 11 16 20   23 30  34  60
        
        #(0,0) (0,1) (0,2) (0,3)
        #(1,0) (1,1) (1,2) (1,3)
        #(2,0) (2,1) (2,2) (2,3)

        rows = len(matrix)
        cols = len(matrix[0])
        l = 0                   #0
        r = rows * cols - 1     #11
        #mid = 5 
        #row = 3 rows 5 is in the middle mid // rows
        #col = 4 cols 5 is mid % cols


        #binary search alg
        while l <= r:
            mid = (l + r) // 2
            #convert mid back into r,c formating
            mr = mid // cols
            mc = mid % cols

            if matrix[mr][mc] > target:
                r = mid - 1

            elif matrix[mr][mc] < target:
                l = mid + 1

            else:
                return True

        return False
