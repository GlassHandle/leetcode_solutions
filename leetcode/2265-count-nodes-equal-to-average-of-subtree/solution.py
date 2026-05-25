# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def averageOfSubtree(self, root: TreeNode) -> int:
        def postorder(root):
            if not root:
                return [0,0]
            left,lh=postorder(root.left)
            right,rh=postorder(root.right) 
            avg=(left+right+root.val)//(lh+rh+1)
            if avg==root.val:
                ans[0]+=1
            return [left+right+root.val,lh+rh+1]
        ans=[0]
        postorder(root)
        return ans[0]