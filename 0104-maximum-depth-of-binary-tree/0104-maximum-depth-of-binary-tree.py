# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
       
        def depth(root)-> int:
            if root is None:
                return 0
            
            rd=1+depth(root.right)
            ld=1+depth(root.left)

            return max(rd,ld)

        return depth(root) #if func has a return value do "return func()"

    
            
            
        