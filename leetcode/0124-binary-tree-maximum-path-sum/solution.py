# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        ans=[-float('inf')]
        def inorder(root):
            if not root:
                return 0
            left = max(inorder(root.left), 0)
            right = max(inorder(root.right), 0)
            ans[0]=max(ans[0],left+right+root.val)
            return max(right,left)+root.val
        inorder(root)
        return ans[0]