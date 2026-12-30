# 2747. Count Zero Request Servers (Medium)
# https://leetcode.com/problems/count-zero-request-servers/

class Solution:
    def countServers(self, n: int, logs: List[List[int]], x: int, queries: List[int]) -> List[int]:
        #input n = total number of servers
        #input logs = [server_id, time]

        #input integer x = start of queries interval

        #output integer arr length queries
        #arr[i] is num servers that did not recieve any requests during the time interval queries[i] - x, queries[i]

        #example 1:
        #n = 3, logs = [1,3] [2,6] [1,5]
        #x = 5
        #queries = [10,11]
        #servers with no requests from [5,10] and [6,11]

        #time 3 : 1
        #     6 : 2
        #     5 : 1

        #hashmap of times mapped to servers
        logs.sort(key=lambda log: log[1])          # sort by time
        sortedQueries = sorted((query, index) for index, query in enumerate(queries))

        windowCnt = defaultdict(int)
        result = [0] * len(queries)
        l = 0      # first log still in the window
        r = 0      # next log to add

        for query, index in sortedQueries:
            # add every request up to this query
            while r < len(logs) and logs[r][1] <= query:
                windowCnt[logs[r][0]] += 1
                r += 1

            # remove requests from before the window
            while l < r and logs[l][1] < query - x:
                server = logs[l][0]
                if windowCnt[server] == 1:
                    del windowCnt[server]
                else:
                    windowCnt[server] -= 1
                l += 1

            result[index] = n - len(windowCnt)

        return result
