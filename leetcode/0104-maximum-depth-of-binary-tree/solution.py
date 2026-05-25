# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        def inorder(root,l,i):
            if not root:
                l.append(i)
                return
            i+=1
            inorder(root.left,l,i)
            inorder(root.right,l,i)
        l=[]
        inorder(root,l,0)
        return max(l)
