# 36. Valid Sudoku (Medium)
# https://leetcode.com/problems/valid-sudoku/

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        #9 rows
        #9 columns
        #9 boxes
        #9 sets
        #row check
        for r in range(0,9):
            seen = set()
            for c in range(0, 9):
                if board[r][c] == ".":
                    continue
                if board[r][c] in seen:
                    return False
                seen.add(board[r][c])

        for c in range(0,9):
            seen = set()
            for r in range(0,9):
                if board[r][c] == ".":
                    continue
                if board[r][c] in seen:
                    return False
                seen.add(board[r][c])

        #r 0 - 2
        #c 0 - 2

        #r = [0,3] [3,6] [6,9]
        #c = [0,3]  ---    ---
        #c = [3,6]  ---
        #c = [6,9]
        for br in range(0,9,3):
            for bc in range(0,9,3):
                seen = set()
                for r in range(br, br + 3):
                    for c in range(bc, bc + 3):
                        if board[r][c] == ".":
                            continue
                        if board[r][c] in seen:
                            return False
                        seen.add(board[r][c])
        return True



        

        #column check
