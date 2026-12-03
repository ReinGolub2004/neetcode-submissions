# 1456. Maximum Number of Vowels in a Substring of Given Length (Medium)
# https://leetcode.com/problems/maximum-number-of-vowels-in-a-substring-of-given-length/

class Solution:
    def maxVowels(self, s: str, k: int) -> int:

        currLen = 0
        maxLen = 0
        count = defaultdict(int)
        vowels = {"a", "e", "i", "o", "u"}
        l = 0

        #r iterates until the end of the string
        for r in range(len(s)):
            #add to the count of strings
            if s[r] in vowels:
                currLen += 1
                count[s[r]] += 1

            

            #if the window is too be we have to shrink and remove from count
            if r - l + 1 > k:
                if s[l] in vowels:
                    count[s[l]] -= 1
                    currLen = sum(count.values())
                l += 1
            maxLen = max(currLen, maxLen)
        
        return maxLen
