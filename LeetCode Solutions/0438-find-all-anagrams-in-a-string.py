# 438. Find All Anagrams in a String (Medium)
# https://leetcode.com/problems/find-all-anagrams-in-a-string/

class Solution:
    def findAnagrams(self, s: str, p: str) -> list[int]:
        #looking for p's anagrams in s
        #make a count of p's characters and do a sliding window of size p returning l when our condition is met
        #0 1 2 3 4 5 6 7 8 9
        #c b a e b a b a c d
        #            l   r

        #0 1 2
        #a b c


        
       
        if len(p) > len(s):
            return []

        result = []
        l = 0
        counts = defaultdict(int)
        for c in p:
            counts[c] += 1

        for r in range(len(p)):
            if s[r] in counts:
                counts[s[r]] -= 1

        if all(values == 0 for values in counts.values()):
            result.append(l)

        while r < len(s) - 1:
 
            if s[l] in counts:
                counts[s[l]] += 1
            l += 1
            r += 1
            if s[r] in counts:
                counts[s[r]] -= 1

            if all(v == 0 for v in counts.values()):
                result.append(l)   

        return result       
       
        #0 1 2 3 4 5 6 7 8 9
        #c b a e b a b a c d
        #    r         
        #counts
        #a : 0
        #b : 0
        #c : 0
