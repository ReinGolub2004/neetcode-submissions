# 102. Binary Tree Level Order Traversal (Medium)
# https://leetcode.com/problems/binary-tree-level-order-traversal/


# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def levelOrder(self, root: TreeNode | None) -> list[list[int]]:
        #Make a BFS traversal of the tree
        if not root:
            return []

        result = []
        q = deque()
        q.append(root)

        
        while q:
            level = []
            for _ in range(len(q)):
                node = q.popleft()
                level.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            result.append(level)
            
        return result



      
            

            #we get the children of everything in the queue and append it to the queue
            #repeat process


        #return result -> list of lists
