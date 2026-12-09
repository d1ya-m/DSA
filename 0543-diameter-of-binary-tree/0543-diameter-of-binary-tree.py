# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        
        dia=0

        def depth(root):
            nonlocal dia

            if root is None:
                return 0
            l=depth(root.left)
            r=depth(root.right)

            dia=max(dia,l+r)

            return 1+max(l,r)
        depth(root)
        return dia