# 131. Palindrome Partitioning (Medium)
# https://leetcode.com/problems/palindrome-partitioning/

class Solution:
    def partition(self, s: str) -> list[list[str]]:
        
        def isPal(piece):
            if piece == piece[::-1]:
                return True
            return False

        res = []
        part = []

        def backtrack(start):

            if start == len(s):
                res.append(part[:])
                return

            for i in range(start + 1, len(s) + 1):

                if isPal(s[start:i]):
                    part.append(s[start:i])
                    backtrack(i)
                    part.pop()

        backtrack(0)
        return res  
                #0 1 2
                #a a b

                #backtrack 0 
                #1 -> 4
                #s([0:1]) = "a"
                ##part = "a"
                #part.pop
                #s[0:2] == "aa"
                #"aa"

                #backtrack 1 
                #2 -> 4
                #s([1:2]) = "a"
                #part = "a" "a"
                #pop = "a"
                #s[1:3] = "ab"
                #end 
                
                #backtrack 2
                #3 -> 4
                #s[2:3] = "b"
                #part = "a" "a" "b"
                #pop part = "a", "a"
                #end

                #backtrack 3
                #res = ["a", "a", "a"]
                


                #0 1 2
                #a a b
