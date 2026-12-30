# 1926. Nearest Exit from Entrance in Maze (Medium)
# https://leetcode.com/problems/nearest-exit-from-entrance-in-maze/

class Solution:
    def nearestExit(self, maze: list[list[str]], entrance: list[int]) -> int:

        #input matrix walkable = "."
        #input matrix not walkable = "+"

        #input entrace (some row, some column)

        #4 directions
        #empty cell is a boarder cell with no wall THAT IS NOT the entrance

        directions = [(1,0), (0,1), (0, -1), (-1,0)]
        rows = len(maze)
        cols = len(maze[0])

        q = deque()

        q.append(entrance)
        maze[entrance[0]][entrance[1]] = "+"

        distance = 0
        while q:
            distance += 1
            for _ in range(len(q)):

                r, c = q.popleft()

                for dr, dc in directions:
                    nr = r + dr
                    nc = c + dc

                    if 0 <= nr < rows and 0 <= nc < cols and maze[nr][nc] == ".":

                        if nr == (rows - 1) or nc == (cols - 1) or (nr == 0) or (nc == 0):
                            return distance

                        else:
                            maze[nr][nc] = "+"
                            q.append((nr,nc))

        return -1

        #["+","+","+"],
        #["+",".","."],
       # ["+","+","+"]
