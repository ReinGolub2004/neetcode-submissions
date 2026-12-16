# 112. Path Sum (Easy)
# https://leetcode.com/problems/path-sum/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        if not root:
            return False

        def dfs(node, pathSum):
            if not node:
                return False
                
            pathSum += node.val
            
            if not node.left and not node.right:
                if pathSum == targetSum:
                    return True
                return False

            return dfs(node.left, pathSum) or dfs(node.right, pathSum)

        return dfs(root, 0)
