# 100. Same Tree (Easy)
# https://leetcode.com/problems/same-tree/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:


        #same(p,q) returns if the subtrees match about the two subtrees starting at p or q
        
        #both empty (not p and not q) -> return True
        if not p and not q:
            return True
        #one empty (not p or not q) -> return False
        if not p or not q:
            return False
        #values differ -> return False
        if p.val != q.val:
            return False
        #combine left and right -> return left and right
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
