# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDepth(self, root: Optional[TreeNode]) -> int:
        def inorder(root,l,i):
            if root.left or root.right:
                if root.left:
                    inorder(root.left,l,i+1)
                if root.right:
                    inorder(root.right,l,i+1)
            else:
                l.append(i)
                return
        if not root:
            return 0
        l=[]
        inorder(root,l,0)
        return min(l)+1