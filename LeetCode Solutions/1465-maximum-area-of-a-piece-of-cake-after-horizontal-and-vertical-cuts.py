# 1465. Maximum Area of a Piece of Cake After Horizontal and Vertical Cuts (Medium)
# https://leetcode.com/problems/maximum-area-of-a-piece-of-cake-after-horizontal-and-vertical-cuts/

class Solution:
    def maxArea(self, h: int, w: int, horizontalCuts: list[int], verticalCuts: list[int]) -> int:
        #greedy

        #input: height, width
        #input: list of horizontal cuts, list of vertical cuts
        #output: largest remaining piece % 10^9 + 7

        #maxheap of areas?

        #h = 6, w = 5 h[1,4] v[2]

        horizontalCuts.sort()
        verticalCuts.sort()
        horizontalCuts.append(h)
        verticalCuts.append(w)

        #h = 6, h[1,4,6]
        #w = 5  v[2,5]
        cur = 0
        best = 0
        for cut in horizontalCuts:
            diff = cut - cur

            if diff > best:
                best = diff

            if best > (h - cut):
                break
            cur = cut

        maxH = best

        cur = 0
        best = 0
        for cut in verticalCuts:
            diff = cut - cur

            if diff > best:
                best = diff

            if best > (w - cut):
                break

            cur = cut

        maxW = best

        return ((maxW * maxH) % ((10 ** 9) + 7))
