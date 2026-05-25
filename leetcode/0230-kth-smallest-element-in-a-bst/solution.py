# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        def inorder(root):
            if not root:
                return
            inorder(root.left)
            count[0]+=1
            if count[0]==k:
                ans.append(root.val)
                return
            inorder(root.right)
        ans=[]
        count=[0]
        inorder(root)
        return ans[0]