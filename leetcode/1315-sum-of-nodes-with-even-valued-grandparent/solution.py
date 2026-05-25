# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumEvenGrandparent(self, root: Optional[TreeNode]) -> int:
        def inorder(root,ans,parent,grand):
            if not root:
                return
            if grand%2==0:
                ans[0]+=root.val
            inorder(root.left,ans,root.val,parent)
            inorder(root.right,ans,root.val,parent)
        ans=[0]
        inorder(root,ans,1,1)
        return ans[0]