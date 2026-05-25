# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:
        def su(root,nu,l):
            if not root:
                return
            nu=nu*10+root.val
            if not root.right and not root.left:
                l.append(nu)
            su(root.left,nu,l)
            su(root.right,nu,l)
        l=[]
        su(root,0,l)
        return sum(l)