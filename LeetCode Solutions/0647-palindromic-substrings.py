# 647. Palindromic Substrings (Medium)
# https://leetcode.com/problems/palindromic-substrings/

class Solution:
    def countSubstrings(self, s: str) -> int:
        #"palapoooo"

        #0: p left i<0  p right p != "a"
        #1: a left p!= "a" a right a != l
        #2: l left = a right = a count +1
        #2 a left a right = p count += 1
        #p left i < 0 p right o invalid
        #3: a bad o bad
        # a l bad p bad
        #o = 0 expand while r = c count +1
        n = len(s)
        count = 0

        for c in range(n):
            count += 1

            l = c - 1
            r = c + 1
            while r < n and s[c] == s[r]:
                count += 1
                r += 1
            while l >= 0 and r < n and s[l] == s[r]:
                count += 1
                l -= 1
                r += 1

        return count
