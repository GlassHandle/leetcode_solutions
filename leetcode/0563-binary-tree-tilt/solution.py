# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findTilt(self, root: Optional[TreeNode]) -> int:
        def postorder(root):
            if not root:
                return 0
            left=postorder(root.left)
            right=postorder(root.right)
            temp=root.val
            root.val=abs(left-right)
            ans[0]+=root.val
            return left+right+temp
        ans=[0]
        postorder(root)
        return ans[0]