# 2379. Minimum Recolors to Get K Consecutive Black Blocks (Easy)
# https://leetcode.com/problems/minimum-recolors-to-get-k-consecutive-black-blocks/

class Solution:
    def minimumRecolors(self, blocks: str, k: int) -> int:

        best = float('inf')
        swaps = 0
        l = 0
        #          0  1  2  3  4  5  6  7  8  9
        #blocks = [W, B, B, W, W, B, B, W, B, W]
        #          l  r  r  r  r  r  r  
        #          1  1  1  2  3  3  3
        for r in range(len(blocks)):
            if blocks[r] == "W":
                swaps += 1 

            if r - l + 1 > k:
                if blocks[l] == "W":
                    swaps -= 1
                l+=1

            if r - l + 1 == k:
                best = min(swaps, best)

        return best
