# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        def tran(p,q):
            if not p and not q:
                return True
            elif not p or not q:
                return False 
            if p.val==q.val:
                return tran(p.left,q.left) and tran(p.right,q.right)
            else:
                return False
        return tran(p,q)