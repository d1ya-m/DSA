# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:

        def valid(root, minl, maxl):

            if root is None:
                return True 
            if root.val<=minl or root.val>=maxl:
                return False
            
            l=valid(root.left,minl, root.val)
            r=valid(root.right, root.val, maxl)

            return (l and r) # BOTH L AND R SUBTREE SHLD BE VALID BST

        return valid(root,-float("inf"), float("inf")) #MUST RETURN INNER FUNC CALL!!
