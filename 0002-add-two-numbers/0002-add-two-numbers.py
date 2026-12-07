# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: ListNode | None, l2: ListNode | None) -> ListNode | None:
        
        t1=l1
        t2=l2
        c=0
        dummy=ListNode(0)
        temp=dummy
        while t1 is not None and t2 is not None:
            s=(t1.val+t2.val+c)%10
            new=ListNode(s)
            temp.next=new
            c=(t1.val+t2.val+c)//10
            temp=temp.next
            t1=t1.next
            t2=t2.next
        while t1 is not None:
            s=(t1.val+c)%10
            new=ListNode(s)
            temp.next=new
            c=(t1.val+c)//10
            temp=temp.next
            t1=t1.next
        while t2 is not None:
            s=(t2.val+c)%10
            new=ListNode(s)
            temp.next=new
            c=(t2.val+c)//10
            temp=temp.next  
            t2=t2.next
        if c!=0:
            new=ListNode(c)
            temp.next=new
        return dummy.next


        