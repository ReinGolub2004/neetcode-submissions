# 206. Reverse Linked List (Easy)
# https://leetcode.com/problems/reverse-linked-list/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:
    #n <- 1    2 -> 3 -> 4 -> 5 -> None
    #p    c    n

        #we must start prev as None
        #curr would be 1
        #curr.next would be 2

        #order of operations
        prev = None
        curr = head

        while curr:

            listNext = curr.next
            curr.next = prev
            prev = curr
            curr = listNext

        return prev
