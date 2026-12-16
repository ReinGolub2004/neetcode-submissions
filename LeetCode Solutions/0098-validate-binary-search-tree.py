# 98. Validate Binary Search Tree (Medium)
# https://leetcode.com/problems/validate-binary-search-tree/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        #bfs comparing popped elements level by level
        #dfs returning true or false up to its parent
        #inorder traversal
        result = []

        def dfs(node):
            if not node:
                return
            dfs(node.left)
            result.append(node.val)
            dfs(node.right)
            
        dfs(root)

        curr = float("-inf")
        for num in result:
            if curr < num:
                curr = num

            else:
                return False

        return True
