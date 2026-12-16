# 130. Surrounded Regions (Medium)
# https://leetcode.com/problems/surrounded-regions/

class Solution:
    def solve(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        #find every O on the border and mark it and its island as safe
        #add it and its island members to seen
        #end by flipping every O we havnt seen to X
        rows = len(board)
        cols = len(board[0])
        directions = [[0,1], [1,0], [-1,0], [0, -1]]
        q = deque()
        seen = set()

        #top row
        r = 0
        for c in range(cols):
            if board[r][c] == "O":
                q.append((r,c))
                seen.add((r,c))
        #bottom row
        r = rows - 1
        for c in range(cols):
            if board[r][c] == "O":
                q.append((r,c))
                seen.add((r,c))
        #left col
        c = 0
        for r in range(1, rows - 1):
            if board[r][c] == "O":
                q.append((r,c))
                seen.add((r,c))

        #right col      
        c = cols - 1
        for r in range(1, rows - 1):
            if board[r][c] == "O":
                q.append((r,c))
                seen.add((r,c))

        #bfs now
        while q:
            r, c = q.popleft()
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == "O" and (nr,nc) not in seen:
                    seen.add((nr,nc))
                    q.append((nr,nc))

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O" and (r,c) not in seen:
                    board[r][c] = "X"
