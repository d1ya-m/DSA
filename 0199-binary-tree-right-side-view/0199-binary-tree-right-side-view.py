# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:

        if root is None:
            return []

        queue = deque([root])
        res = []

        while queue:
            n = len(queue)

            for i in range(n):
                node = queue.popleft()

                if node.left:
                    queue.append(node.left)

                if node.right:
                    queue.append(node.right)

                # Last node at the current level
                if i == n - 1:
                    res.append(node.val)

        return res