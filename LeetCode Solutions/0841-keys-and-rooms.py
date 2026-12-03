# 841. Keys and Rooms (Medium)
# https://leetcode.com/problems/keys-and-rooms/

class Solution:
    def canVisitAllRooms(self, rooms: list[list[int]]) -> bool:
        #variable to keep track of rooms visited 
        visited = set()

        #dfs algortithm starting at 0

        def dfs(i):
            visited.add(i)
            for j in rooms[i]:
                if j not in visited:
                    dfs(j)
        dfs(0)




        return len(visited) == len(rooms)
