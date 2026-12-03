# 1876. Substrings of Size Three with Distinct Characters (Easy)
# https://leetcode.com/problems/substrings-of-size-three-with-distinct-characters/

class Solution:
    def countGoodSubstrings(self, s: str) -> int:
        # 0 1 2 3 4 5 6 7 8 9
        # a a b a a b c a b c
        #   l     r
        # (b)
         
        count = defaultdict(int)
        l = 0
        good = 0

        for r in range(len(s)):
            
            count[s[r]] += 1

            if r - l + 1 > 3:
                count[s[l]] -= 1
                if count[s[l]] == 0:
                    del count[s[l]]
                
                l+=1


            if r - l + 1 == 3:
                if len(count) == 3:
                    good += 1

        return good
