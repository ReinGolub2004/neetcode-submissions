# 55. Jump Game (Medium)
# https://leetcode.com/problems/jump-game/

class Solution:
    def canJump(self, nums: list[int]) -> bool:
        #[0  1  2  3  4]
        #[3, 2, 1, 0 ,4]
        #[3  3  3  3  8]
        
        #[0  1  2  3  4  5  6  7]  -> 7 is the goal
        #[5  3  0  0  0  2  0  0]
        #[5  4  2  3  4  7  6  7]

        #[0  1  2  3  4  5  6  7]
        #[3  0  2  0  1  1  1  1]
        #[3  1  4  3  5  6  7  8]

        farthest = 0

        #every square we can jump to put in seen set then we can check during iteration
        for i in range(len(nums)):
            if i > farthest:
                return False
            farthest = max(farthest, i + nums[i])
        return True
