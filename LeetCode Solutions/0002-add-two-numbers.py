# 2. Add Two Numbers (Medium)
# https://leetcode.com/problems/add-two-numbers/

# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        dummy = ListNode(0)
        head = dummy
        carry = 0

        while l1 or l2 or carry == 1:
            nodeSum = 0

            if carry == 1:
                nodeSum += carry
            carry = 0

            if l1 and l2:
                nodeSum += (l1.val + l2.val)
                l1 = l1.next
                l2 = l2.next


            elif l1:
                nodeSum += l1.val
                l1 = l1.next

            elif l2:
                nodeSum += l2.val
                l2 = l2.next

            if nodeSum >= 10:
                    carry = 1
                    nodeSum = nodeSum % 10

            dummy.next = ListNode(nodeSum)
            dummy = dummy.next


        return head.next
