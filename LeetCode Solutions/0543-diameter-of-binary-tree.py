# 543. Diameter of Binary Tree (Easy)
# https://leetcode.com/problems/diameter-of-binary-tree/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.best = 0
        
        def dfs(node):

            if not node:
                return 0
            
            left = dfs(node.left)
            right = dfs(node.right)

            self.best = max(self.best, left + right)
            return 1 + max(left, right)
        
        dfs(root)
        return self.best
