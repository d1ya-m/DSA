# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reorderList(self, head: ListNode | None) -> None:
        """
        Do not return anything, modify head in-place instead.

        """
    
        slow=head
        fast=head
        while fast!=None and fast.next!=None:
            slow=slow.next
            fast=fast.next.next


        prev=None
        curr=slow.next #??
        slow.next=None

        while(curr!=None):
            next=curr.next
            curr.next=prev
            prev=curr
            curr=next

        t2=prev
        t1=head


        while t1!=None and t2!=None:
            next1=t1.next
            t1.next=t2

            next2=t2.next
            t2.next=next1
            
            t1=next1
            t2=next2
        return head

        
 