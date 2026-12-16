# 79. Word Search (Medium)
# https://leetcode.com/problems/word-search/

class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        #4 directions
        #cant visit the same cell twice
        #dfs starting at starting character, mark visited indices in a set that gets passed through the dfs
        #add potential starts to a queue and pop them into a dfs
        #make the string into a list of its characters so we can index it
        stringList = []
        starts = deque()
        directions = [(0,1), (1,0), (-1,0), (0,-1)]
        flag = False
        for c in word:
            stringList.append(c)

        def dfs(r, c, i, seen):
            i += 1
            if i == len(word):
                return True

            for dr, dc in directions:
                nr = r + dr
                nc = c + dc
                if (nr,nc) not in seen and 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == stringList[i]:
                    seen.add((nr,nc))
                    if dfs(nr, nc, i, seen):
                        return True
                    seen.remove((nr,nc))
            return False



        rows = len(board)
        cols = len(board[0])
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == stringList[0]:
                    starts.append((r,c))

        while starts and flag == False:
            r, c = starts.popleft()
            seen = {(r,c)}
            i = 0
            if dfs(r, c, i, seen):
                flag = True
        return flag
