# 105. Construct Binary Tree from Preorder and Inorder Traversal (Medium)
# https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:

        #hashmap for index in inorder?

        indexMap = {}
        for i, v in enumerate(inorder):
            indexMap[v] = i

        self.pre = 0

        def build(l, r):
            if l > r:
                return None

            root = TreeNode(preorder[self.pre])
            self.pre += 1

            mid = indexMap[root.val]


            root.left = build(l, mid - 1)
            root.right = build(mid + 1, r)
            return root



        return build(0, len(inorder) - 1)



        #preorder = [3,9,20,15,7], inorder = [9,3,15,20,7]
        #self.pre = 0
        #indexMap 9:0, 3:1, 15:2, 20:3, 7:4

        #build(0,4)
        #root = preorder[0] = 3
        #pre = 1
        #mid = indexmap[3] = 1

            #left = build(0,0)
            #l = 0 r = 0
            #root = pre[1] = 9
            #pre = 2
            #mid = 0
                #l (0, -1) -> none
                #r (1, 0) -> none
        #returns 9

            #right = build (2, 4)
            #root = pre[2] = 20
            #pre is now 3
            #mid = 3
                #left = (2,2)
                #root = pre[3] = 15
                #pre is now 4
                #mid = indexmap[15] = 2
                    #left = (2, 1)
                        #none
                    #right (3, 2)
                        #none

                #return 15

                #right =



                #right = (4, 4)
