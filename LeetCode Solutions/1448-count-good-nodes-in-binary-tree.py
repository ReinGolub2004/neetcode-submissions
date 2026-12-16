# 1448. Count Good Nodes in Binary Tree (Medium)
# https://leetcode.com/problems/count-good-nodes-in-binary-tree/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.count = 0
        def dfs(node, maximum):
        
            if node.val >= maximum:
                maximum = node.val
                self.count += 1

            if node.left:
                dfs(node.left, maximum)
                
            if node.right:
                dfs(node.right, maximum)
        
        dfs(root, root.val)
        return self.count
