# 242. Valid Anagram (Easy)
# https://leetcode.com/problems/valid-anagram/

from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        count = defaultdict(int)
        # 1. If the lengths are different, return False

        if len(s) != len(t):
            return False
         

        for c in s:
            count[c] += 1

        for c in t:
            count[c] -= 1

        for values in count.values():

            if values != 0:
                return False
        return True

        
        # 2. One dict: for each char in s, add 1
        # 3. For each char in t, subtract 1
        # 4. If every count is 0, return True; otherwise return False
