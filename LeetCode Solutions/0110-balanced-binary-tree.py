# 110. Balanced Binary Tree (Easy)
# https://leetcode.com/problems/balanced-binary-tree/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:
        #dfs
        self.balanced = True

        def dfs(node):
            if not node:
                return 0

            l = dfs(node.left)
            r = dfs(node.right)

            if l > r + 1 or r > l + 1:
                self.balanced = False
            

            return max(l, r) + 1
        
        dfs(root)
        return self.balanced
