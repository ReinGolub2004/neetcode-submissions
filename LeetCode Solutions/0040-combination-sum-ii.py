# 40. Combination Sum II (Medium)
# https://leetcode.com/problems/combination-sum-ii/

class Solution:
    def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
        #immedietly thinking dp with dp 0 -> target
        #0  1 2 3 4 5 6
        #10 1 2 7 6 1 5

        #   0 1 2 3 4 5 6 7 8
        #dp[0 1 1 0 0 0 0 0 0]  -> need to return combinations not num combinations

        #seen set
        #now im thinking recursion w/ backtracking and a combination seen set
        #seen 1, 7 [1,1] [1,7] [1,1,7]
        #            []
        #      1      1      7 
        #      
        #    [1,1]   [1,7]   [] 
        #  [1,1,7]no return [1,7]

        #1 1 7

        seen = set()
        path = []
        res = []
        x = len(candidates)
        def backtrack(start, currSum):
            
            if currSum == target:
                res.append(path[:])
                return

            
            for i in range(start, x):
                newSum = currSum + candidates[i]
                if newSum <= target:
                    path.append(candidates[i])
                    temp = sorted(path)
                    temp = tuple(temp)

                    if temp not in seen:
                        seen.add(temp)
                        backtrack(i + 1, newSum)
                    path.pop()
        
        
        
        backtrack(0,0)
        return res
        # 0  1  2
        #[1, 7, 1]

        #backtrack(0,0)
        #0 -> 3
        #[1,7,1]
        #0 new sum = 1 path = [1] temp = [1] add [1] to seen backtrack(1,1)


        #backtrack(1,1)
        #1 -> 3
        #[7,1]
        #1 new sum = 8
        #path = [1,7] temp = [1,7] seen = [1] [1,7]
        #returned from prev pop off 7
        #temp = [1]
        #path = [1,1], temp = [1,1] seen = [1] [1,1] [1,7]
        #sum = 3 call backtrack(3,2)

        #backtrack(2,8)
        #currSum = 8
        #res appended [1,7]
        #return
                        






        #backtrack(0, 0)
        #0
