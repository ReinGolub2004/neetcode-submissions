# 567. Permutation in String (Medium)
# https://leetcode.com/problems/permutation-in-string/

class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        if len(s1) > len(s2):
            return False

        counts = defaultdict(int)
        for c in s1:
            counts[c] += 1

        # first window: s2[0 .. len(s1)-1]
        for r in range(len(s1)):
            if s2[r] in counts:
                counts[s2[r]] -= 1
        if all(v == 0 for v in counts.values()):
            return True

        # slide: the window is always s2[r - len(s1) + 1 .. r]
        for r in range(len(s1), len(s2)):
            if s2[r] in counts:              # char coming in
                counts[s2[r]] -= 1
            out = s2[r - len(s1)]            # char leaving
            if out in counts:
                counts[out] += 1
            if all(v == 0 for v in counts.values()):
                return True

        return False
