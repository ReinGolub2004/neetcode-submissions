# 572. Subtree of Another Tree (Easy)
# https://leetcode.com/problems/subtree-of-another-tree/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        
        def isSameTree(p, q):
            if not p and not q:
                return True
            if not p or not q or p.val != q.val:
                return False
            return isSameTree(p.left, q.left) and isSameTree(p.right, q.right)
        
        def dfs(p, q):
            if not p:
                return False
            if isSameTree(p,q):
                return True
            return dfs(p.left, q) or dfs(p.right, q)

        return dfs(root, subRoot)

            
           
                
            






        
        
        dfs(root,subRoot)
