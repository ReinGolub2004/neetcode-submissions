# 1647. Minimum Deletions to Make Character Frequencies Unique (Medium)
# https://leetcode.com/problems/minimum-deletions-to-make-character-frequencies-unique/

class Solution:
    def minDeletions(self, s: str) -> int:
        #input string (lowercase english letters) 0 -> 25
        #100000 long so o(n) solution is needed or nlogn
        #we can delete every char

        #a a a b b b c c
        #count dictionary
        #a : 3
        #b : 3
        #c : 2

        #can be a max of 26 counts so sorting is fine on the counts

        #3, 3, 2

        #2, 1, 3, 2

        #3, 2, 2, 1

        #8, 5, 1, 2, 3, 4

        #8, 5, 5, 4, 2, 1

        #8, 5, 4, 3, 2, 1 -> look it it equals neighbor behind and subtract 1 add to count resort

        #5, 5, 5, 5

        #5, 5, 4, 4
        bad = True
        counts = defaultdict(int)
        for char in s:
            counts[char] += 1

        countList = []
        for count in counts.values():
            countList.append(count)
        swaps = 0

        while bad:
            seen = set()
            x = 0
            for i in range(len(countList)):

                if countList[i] in seen and countList[i] != 0:
                    countList[i] -= 1
                    swaps += 1

                else:
                    seen.add(countList[i])
                    x += 1

                if x == len(countList):
                    return swaps

        #3, 3, 2

        #seen(3)
        #seen(3,2) swaps = 1

        #seen = (3, 2, 1) swaps = 2
