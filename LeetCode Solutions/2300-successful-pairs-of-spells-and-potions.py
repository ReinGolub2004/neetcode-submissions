# 2300. Successful Pairs of Spells and Potions (Medium)
# https://leetcode.com/problems/successful-pairs-of-spells-and-potions/

class Solution:
    def successfulPairs(self, spells: list[int], potions: list[int], success: int) -> list[int]:
        
        count = [0] * (max(potions) + 1)
        for potion in potions:
            count[potion] += 1
        currSum = 0
        sumArr = []
        for i in range(len(count)):
            currSum += count[i]
            sumArr.append(currSum)
        
        result = []
        n = len(potions)
        biggest = max(potions)

        for spell in spells:
            need = success // spell
            if success % spell != 0:
                need += 1

            if need <= biggest:
                result.append(n - sumArr[need] + count[need])
            else:
                result.append(0)

        return result
