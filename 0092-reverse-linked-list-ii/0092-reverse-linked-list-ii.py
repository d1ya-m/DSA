# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head, left, right):

        dummy = ListNode(0)
        dummy.next = head

     
        t1 = dummy
        for i in range(left - 1):
            t1 = t1.next

    
        curr = t1.next
        prev = None

        for i in range(right - left + 1):
            nextt = curr.next
            curr.next = prev
            prev = curr
            curr = nextt

      
        t1.next.next = curr
        t1.next = prev

        return dummy.next
