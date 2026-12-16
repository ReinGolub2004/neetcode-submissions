# 21. Merge Two Sorted Lists (Easy)
# https://leetcode.com/problems/merge-two-sorted-lists/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        dummy = ListNode(0)
        tail = dummy
        
        while list1 and list2:
            
            if list1.val < list2.val:
                tail.next = list1
                tail = tail.next
                list1 = list1.next

            else:
                tail.next = list2
                tail = tail.next
                list2 = list2.next
        
        if not list1:
            tail.next = list2

        else: 
            tail.next = list1

        return dummy.next
