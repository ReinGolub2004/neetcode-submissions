# 3. Longest Substring Without Repeating Characters (Medium)
# https://leetcode.com/problems/longest-substring-without-repeating-characters/

class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        #longest substring
        #initial vars
        curr = 0
        maxLen = 0
        l = 0
        #counter is going to remember counts of instances of a certain character
        #key is going to be the letter and value is going to be the count of that in window
        counter = defaultdict(int)

        #increments right up until end of the string
        for r in range(len(s)):
            #add to the current streak
            curr += 1
            counter[s[r]] += 1
            
            #move left up until theres no duplicates in the window
            while counter[s[r]] == 2:
            #increment the left pointer to satisfy condition
                counter[s[l]] -= 1
                l += 1
                curr -=1
            #remove from the current streak 
            maxLen = max(curr, maxLen)
        return maxLen
