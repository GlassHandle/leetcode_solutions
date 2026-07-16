# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minCameraCover(self, root: Optional[TreeNode]) -> int:
        def inorder(root):
            if not root:
                return 1,0 #depend on parent,not placed
            a,ans1=inorder(root.left)
            b,ans2=inorder(root.right)
            if a==0 or b==0: #camera needed
                return 2,ans1+ans2+1   #camera placed
            if a==2 or b==2:
                return 1,ans1+ans2    
            return 0,ans1+ans2
        x,y=inorder(root)
        if x==0:
            return y+1
        return y