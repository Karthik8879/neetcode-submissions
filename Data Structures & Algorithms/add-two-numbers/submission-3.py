# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummyNode = ListNode(0)
        dummy = dummyNode
        carry = 0
        while l1 and l2:
            sums = l1.val + l2.val
            sums += carry
            carry = sums // 10
            val = sums % 10
            dummy.next = ListNode(val)
            l1 = l1.next
            l2 = l2.next
            dummy = dummy.next

        while l1:
            sums = l1.val + carry
            carry = sums // 10
            val = sums % 10
            dummy.next = ListNode(val)
            dummy = dummy.next
            l1 = l1.next
        while l2:
            sums = l2.val + carry
            carry = sums // 10
            val = sums % 10
            dummy.next = ListNode(val)
            dummy = dummy.next
            l2 = l2.next
        if carry != 0:
            dummy.next = ListNode(carry)
        return dummyNode.next;