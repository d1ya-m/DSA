# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isBalanced(self, root: TreeNode | None) -> bool:

      
        
        def check(root):

            if root is None:
                return 0
            l=check(root.left)
            r=check(root.right)

            if abs(l-r)>1:
                return -1
            if l==-1 or r==-1:
                return -1

            return 1+max(l,r)
        
        return check(root)!=-1