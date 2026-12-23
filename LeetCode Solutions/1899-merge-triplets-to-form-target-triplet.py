# 1899. Merge Triplets to Form Target Triplet (Medium)
# https://leetcode.com/problems/merge-triplets-to-form-target-triplet/

class Solution:
    def mergeTriplets(self, triplets: list[list[int]], target: list[int]) -> bool:
        #input is 2d int array of triplets
        #output boolean true or false we can obtain target

        #  0 1 2
        #0[2,5,3]
        #1[1,8,4]
        #2[1,7,5]

        #[2,7,5] target
        rows = len(triplets)
        potential = []
        for r in range(rows):
            if triplets[r][0] <= target[0] and triplets[r][1] <= target[1] and triplets[r][2] <= target[2]:
        
                potential.append(r)
        seen = set()
        for r in potential:
            for c in range(3):
                if triplets[r][c] == target[c]:
                    seen.add(c)
                    if len(seen) == 3:
                        return True
        return False
