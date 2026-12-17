# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        
        def good(root, lim):
           
            if root is None:
                return 0
            count=0
            if root.val>=lim:
                count=1
            
            left=good(root.left, max(lim, root.val))
            right=good(root.right, max(lim,root.val))

            return count+left+right
                
        return good(root, -float("inf"))