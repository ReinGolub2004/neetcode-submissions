# 5. Longest Palindromic Substring (Medium)
# https://leetcode.com/problems/longest-palindromic-substring/

class Solution:
    def longestPalindrome(self, s: str) -> str:
        #0 1 2 3 4 5 6 7 8 9 10 11 12 
        #r a c e c a r c a b b  a  c
        #r left no right no best = 1
        #a l = r l -= 1 r += 1 r != l invalid
        #c l!= r invalid
        #e l == r valid -> len = r - l + 1
        #l -= 1 r += 1  == r len = r - l + 1 = 5
        #l -= 1 r += 1 == r = len r - l + 1 = 7
        #l -= 1 not in range and make r = l starting a new center
        #r = 7 l = 7 6 != 8, 7 != 9, 

        #9 case 2 even length palindrome
        #if r == center, r += 1 if r == l continue else compare the diff of r and center

        #two pointers -> n^2 solution ~1m iterations on 1000 len str
        #0 1 2 3 4 5 6 7 8 9 10 11 12 
        #r a c e c a r c a b b  a  c

        c = 0
        best = 0

        for c in range(len(s)):

            r = c
            l = c

            while r < len(s) and s[r] == s[c]:
                if r - c + 1 > best:
                    best = r - c + 1
                    indices = (c,r)
                r += 1  
                
            l -= 1
            while l >= 0 and r < len(s) and s[l] == s[r]:

                if r - l + 1 > best:
                    best = r - l + 1
                    indices = (l,r)

                r += 1
                l -= 1

        l, r = indices[0], indices[1]

        return s[l:r+1]
