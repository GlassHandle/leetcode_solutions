# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def flatten(self, root: Optional[TreeNode]) -> None:
        def inorder(root):
            nonlocal curr
            if not root:
                return
            a=root.left
            b=root.right
            curr.right=root
            curr.left=None
            curr=curr.right
            inorder(a)    
            inorder(b)
        if not root:
            return
        curr=root
        a=root.left
        b=root.right
        if a:
            inorder(a)
        if b:
            inorder(b)