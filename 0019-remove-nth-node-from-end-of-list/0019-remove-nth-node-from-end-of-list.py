# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:

        #len-n-1
        len=0
        temp=head
        while temp!=None:
            temp=temp.next
            len+=1
        if n==len:
            return head.next
        if head == None:
            return None

        temp=head

        for i in range(len-n-1):
            temp=temp.next
        temp.next=temp.next.next
        return head


        