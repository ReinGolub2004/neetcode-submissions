# 17. Letter Combinations of a Phone Number (Medium)
# https://leetcode.com/problems/letter-combinations-of-a-phone-number/

class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        #build list of letter possibilities for each letter
        #use backtracking to try all combinations

        adj = {}
        adj["2"] = "abc"
        adj["3"] = "def"
        adj["4"] = "ghi"
        adj["5"] = "jkl"
        adj["6"] = "mno"
        adj["7"] = "pqrs"
        adj["8"] = "tuv"
        adj["9"] = "wxyz"
        
        res = []
        path = []
        
        def backtrack(start):
            if start == len(digits):
                temp = "".join(path)
                res.append(temp)
                return
            
            for char in adj[digits[start]]:
                path.append(char)
                backtrack(start + 1)
                path.pop()


        backtrack(0)
        return res
