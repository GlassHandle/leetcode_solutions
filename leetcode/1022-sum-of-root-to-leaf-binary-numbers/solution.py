# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumRootToLeaf(self, root: Optional[TreeNode]) -> int:
        def order(root,l,s):
            if not root:
                return 
            s=s*10+root.val
            if not root.left and not root.right:
                l.append(str(s))
                return
            order(root.left,l,s)
            order(root.right,l,s)
        l=[]
        order(root,l,0)
        ans=0
        for i in l:
            ans+=int(i,2)
        return ans