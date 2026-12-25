# 106. Construct Binary Tree from Inorder and Postorder Traversal (Medium)
# https://leetcode.com/problems/construct-binary-tree-from-inorder-and-postorder-traversal/

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, inorder: list[int], postorder: list[int]) -> TreeNode | None:

        indexCnt = {}
        for i, v in enumerate(inorder):
            indexCnt[v] = i

        self.postRoot = len(postorder) - 1

        def build(l, r):
            if l > r:
                return None


            root = TreeNode(postorder[self.postRoot])
            self.postRoot -= 1
            mid = indexCnt[root.val]


            root.right = build(mid + 1, r)
            root.left = build(l, mid - 1)

            return root
                #   0 1  2 3  4
        #inorder = [9,3,15,20,7],
      #postorder = [ , , , , ]
        return build(0, len(postorder) - 1)


      #build(0, 4)
      #root = post[4] = 3
      #post = 3 now
      #mid = 1
      #build right
            #build(2, 4)
            #root = post[3] = 20
            #post = 2 now
            #mid = 3
                #build(4,4)
                    #root = post[2] = 7
                    #post = 1 now
                    #mid = 4
                        #build(5,4)
                            #None
                        #build(4,3)
                            #None
                #Return 7
                #build(2,2)
                    #root = post 1 = 15
                    #post = 0 now
                    #mid = 2
                        #right = (3,2)
                        #left = (2,1)
                    #return 15
            #return 20
      #build left
      #     build(0,0)
            #root = 9
            #post = -1
            #mid = 0
                #build (1,0)
                #build (0, -1)
            #return 9

        #return 3
