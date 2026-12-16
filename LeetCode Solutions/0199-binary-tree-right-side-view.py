# 199. Binary Tree Right Side View (Medium)
# https://leetcode.com/problems/binary-tree-right-side-view/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        #do a bfs, add left to queue first -> 
        #add the last popped to a result list
        q = deque()
        result = []
        q.append(root)
        if not root:
            return []

        while q:
            for _ in range(len(q)):
                node = q.popleft()
                if node.left:
                    q.append(node.left)

                if node.right:
                    q.append(node.right)

            result.append(node.val)
        return result
