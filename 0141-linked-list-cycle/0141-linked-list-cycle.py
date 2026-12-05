# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        flag=False
        slow=head
        fast=head
        while fast != None and fast.next!=None:
            fast=(fast.next).next
            slow=slow.next
            if slow==fast:
                flag=True
                break
        if flag==True:
            return True
        return False
        