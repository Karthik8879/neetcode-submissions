# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        if head is None or head.next is None:
            return
        middle = self.findMiddleNode(head)
        secondHead = middle.next
        middle.next = None
        secondHead = self.reverseList(secondHead)
        firstHead = head

        while firstHead and secondHead:
            firstNext = firstHead.next
            secondNext = secondHead.next
            firstHead.next = secondHead
            secondHead.next = firstNext

            firstHead = firstNext
            secondHead = secondNext
        
    def reverseList(self, head: Optional[ListNode]) -> None:
        if head == None:
            return head
        curr = head
        prev = None
        next = None
        while curr:
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next
        return prev
    
    def findMiddleNode(self, head: Optional[ListNode]) -> None:
        if head == None:
            return head
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow
