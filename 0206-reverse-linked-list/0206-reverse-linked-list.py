# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None): 
#         self.val = val
#         self.next = next
class Solution:
    def reverseList(self, head: ListNode | None) -> ListNode | None:

        dummy=ListNode(0) #creating a node
        dummy.next=head
        prev=None #just pointers
        curr=head

        while (curr!=None):
            next=curr.next
            curr.next=prev 
            prev=curr
            curr=next
        return prev
        