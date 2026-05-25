# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:
        def path(root,s,t,ans):
            if not root:
                return
            s+=root.val
            if root.left==None and root.right==None:
                print(s)
                if s==t:
                    ans[0]=1
                return
            path(root.left,s,t,ans)
            path(root.right,s,t,ans)
        ans=[0]
        path(root,0,targetSum,ans)
        return True if ans[0]==1 else False