# 138. Copy List with Random Pointer (Medium)
# https://leetcode.com/problems/copy-list-with-random-pointer/

"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        dummy = Node(0)
        oldCurr = head
        newCurr = dummy
        oldToNew = {}


        while oldCurr:
            #create a new node using the node class and add it to the result list with corresponding random
            #store the randoms in a stack and add them once we have made it through the list 
            value = oldCurr.val
            newCurr.next = Node(value)
            oldToNew[oldCurr] = newCurr.next
            oldCurr = oldCurr.next
            newCurr = newCurr.next

        for old, new in oldToNew.items():
            if old.random:
                oldToNew[old].random = oldToNew[old.random]
        
        return dummy.next
