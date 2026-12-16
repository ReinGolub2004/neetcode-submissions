# 399. Evaluate Division (Medium)
# https://leetcode.com/problems/evaluate-division/

class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        #equations[i] = [Ai, Bi]
        #values[i] represent Ai / Bi
        #each Ai or Bi is a string that represents a single variable
        #queries[j] = [Cj , Dj] represents the jth query wehre you must find the answer for Cj / Dj
        #return the answers to all queries and if a single answer cant be determined return -1.0

        #equations = [["a","b"],["b","c"]]
        #values = [2.0 , 3.0]
        #queries = [["a","c"],["b","a"],["a","e"],["a","a"],["x","x"]]

        adj = defaultdict(list)
        validNodes = set()
        i = -1
        result = []

        for a, b in equations:
            i += 1
            adj[a].append((b, (1/values[i])))
            adj[b].append((a, values[i]))

        def bfs(c, d):
            q = deque([(d, 1.0)])
            seen = {d}
            while q:
                node, ans = q.popleft()
                for target, val in adj[node]:
                    if target in seen:
                        continue
                    newAns = ans * val
                    if target == c:
                        return newAns
                    seen.add(target)
                    q.append((target, newAns))
            return -1

        for c, d in queries:
            if c not in adj or d not in adj:
                result.append(-1.0)
            elif c == d:
                result.append(1.0)
            else:
                result.append(bfs(c, d))
                
        return result
