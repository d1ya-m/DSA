# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:


        if list1==None and list2==None:
            return None
        if list1==None:
            return list2
        if list2==None:
            return list1
    
        temp1=list1
        temp2=list2

        dummy=ListNode(0)
        temp=dummy
        
        while temp1!=None and temp2!=None:

            if temp1.val<=temp2.val:
                temp.next=temp1
                temp1=temp1.next
            else:
                temp.next=temp2
                temp2=temp2.next
            temp=temp.next

        while temp1!=None:
            temp.next=temp1
            temp1=temp1.next
            temp=temp.next

        while temp2!=None:
            temp.next=temp2
            temp2=temp2.next
            temp=temp.next
        return dummy.next


        