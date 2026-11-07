# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: TreeNode | None) -> list[int]:
        result=[]
        def rec(r):
            if r is None:
                return
            rec(r.left)
            result.append(r.val)
            rec(r.right)
        rec(root)
        return result
        # print(root?.left)
        # print(root?.right)
    