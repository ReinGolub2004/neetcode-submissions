# 236. Lowest Common Ancestor of a Binary Tree (Medium)
# https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
    #first node where a dfs returns both p and q nodes
        self.answer = None

        def dfs(node):
            if not node:
                return False

            left = dfs(node.left)
            right = dfs(node.right)

            if (left or right) and (node == p or node == q):
                self.answer = node
                return False

            elif left and right:
                self.answer = node
                return False

            if left or right or node == p or node == q:
                return True
            else:
                return False

        dfs(root)
        return self.answer
