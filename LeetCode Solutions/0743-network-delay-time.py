# 743. Network Delay Time (Medium)
# https://leetcode.com/problems/network-delay-time/

class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        edges = defaultdict(list)
        for source, target, time in times:
            edges[source].append((target, time))

        heap = [(0,k)]
        dist = {}
        
        while heap:
            time, node = heapq.heappop(heap)
            
            if node not in dist:

                dist[node] = time
                for neighbor, weight in edges[node]:
                    if neighbor not in dist:
                        newTime = time  + weight
                        heapq.heappush(heap, (newTime, neighbor))
            
        if len(dist) == n:
            return max(dist.values())
        else:
            return -1
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        
        #edges = defaultdict(list)
        #self.minTime = defaultdict(lambda: float("inf"))
        #self.minTime[k] = 0
        #we need a list of edges leaving that node and their weights, store them as a tupe in that dict
        #2 : (1, 1), (1, 3)
        #3 : (4, 1)
        
        #build adjacency list
        #for source, target, time in times:
            #edges[source].append((target, time))


        #def dfs(node, dist):

            #for target, time in edges[node]:
                #if (dist + time) < self.minTime[target]:
                    #newTime = dist + time
                    #self.minTime[target] = newTime
                    #dfs(target, newTime)
        #dfs(k,0)
        
        #maxTime = 0
        #for i in range(1, n + 1):
        #    if self.minTime[i] == float("inf"):
        #       return -1
        #    maxTime = max(maxTime, self.minTime[i])
        #return maxTime
