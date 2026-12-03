# 547. Number of Provinces (Medium)
# https://leetcode.com/problems/number-of-provinces/

class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        #what defines a neighbor
        #if isConnected[i][j] == 1
        #for each city i, find its neighbors looping through j where j is in the range of isConnected
        #if a city is only neighboring itself automatically add it as its own province
        #when we find a neighbor that isnt itself we immedietly go down the rabbit hole of trying to find every connection
        #mark it as a seen connection by disconnecting it making it 0
        
        
        n = len(isConnected)
        seen = set()
        provinces = 0

        def dfs(i):
            #mark city i as seen
            seen.add(i)

            #check every possible neighbor j
            for j in range(n):
            #if they are neighbors and we havnt seen j yet
                if isConnected[i][j] == 1 and j not in seen:
                    dfs(j)

        for i in range(n):
            if i not in seen:
                provinces += 1
                dfs(i)

        return provinces

        #0 1 2
    #0  [1 0 1]
    #1  [0 1 0]
    #2  [1 0 1]

#0 -> 0 not in seen add a province and call dfs on city 0
#0 is now in seen 0 is in seen 1 is 0 and 2 is not in seen
#2 is now in seen 0 is in seen 2 is in seen our dfs now doesnt call anything we have explored 0 and 2 province
#for loop goes to 1 now 1 isnt in seen so we add a new province and call dfs on 1 not connected to anything
#for loops goes to 2 its in seen so the alg ends and returns 2
