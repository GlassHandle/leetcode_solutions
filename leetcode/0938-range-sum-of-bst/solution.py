# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rangeSumBST(self, root: Optional[TreeNode], low: int, high: int) -> int:
        def order(root):
            if not root:
                return
            if high>=root.val>=low:
                ans[0]+=root.val 
                order(root.left)
                order(root.right) 
            elif root.val>high:
                order(root.left)
            elif root.val<low:
                order(root.right)
        ans=[0]
        order(root)
        return ans[0]