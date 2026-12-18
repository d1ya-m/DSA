# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def removeLeafNodes(self, root: TreeNode | None, target: int) -> TreeNode | None:

        def delete(root, val):
            if root is None:
                return None
            
            root.left=delete(root.left, val)

            root.right=delete(root.right,val)     

            if root.val==val and root.left is None and root.right is None: #only del leaf
                return None
            return root
             

        return delete(root,target)

           
                   