# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDepth(self, root: TreeNode | None) -> int:
        def depth(r):
            if r is None:
                return 0
            if r.left is None:
                return 1+depth(r.right)
            if r.right is None:
                return 1+depth(r.left)
            return 1+min(depth(r.left),depth(r.right))
        return depth(root)