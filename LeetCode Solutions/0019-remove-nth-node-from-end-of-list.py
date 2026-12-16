# 19. Remove Nth Node From End of List (Medium)
# https://leetcode.com/problems/remove-nth-node-from-end-of-list/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        
        # 1    2    3    4    5    6
        #dummy 1 -> 2 -> 3 -> 4 -> 5
        
        #theres a chance that we remove the head of the list based on n so we should use a dummy node.
        #cnt = 6 we want to stop on the cnt - nth node and change its pointer
        
        
        
        #walk through the list and get a count of nodes
        dummy = ListNode(0)
        tail = dummy
        curr = head
        #cnt accounts for new dummy node
        cnt = 1
        #count how many nodes in the linked list
        while curr:
            #build dummy linked list
            tail.next = curr
            tail = tail.next
            #count how many nodes there are including dummy in LL
            curr = curr.next
            cnt += 1

        steps = cnt - n
        #4
        tail = dummy
        while steps > 1:
            steps -= 1
            tail = tail.next
        
        #tail is now the node before the one we must remove
        tail.next = tail.next.next
        return dummy.next
