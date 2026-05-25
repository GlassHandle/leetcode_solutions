# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        def preorder(root,m,ans):
            if not root:
                return
            m=max(root.val,m)
            if root.val>=m:
                ans[0]+=1
            preorder(root.left,m,ans)
            preorder(root.right,m,ans)
        ans=[0]
        preorder(root,root.val,ans)
        return ans[0]