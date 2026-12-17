# 230. Kth Smallest Element in a BST (Medium)
# https://leetcode.com/problems/kth-smallest-element-in-a-bst/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        #kth smallest value one indexed
        #inorder traversal
        result = []
        def dfs(node, cnt):
            if not node:
                return

            dfs(node.left, cnt)
            result.append(node.val)
            dfs(node.right, cnt)

        dfs(root, 0)
        return result[k-1]
