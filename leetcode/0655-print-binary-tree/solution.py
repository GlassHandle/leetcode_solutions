# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def printTree(self, root: Optional[TreeNode]) -> List[List[str]]:
        def getheight(root):
            if not root:
                return -1
            return 1+max(getheight(root.left),getheight(root.right))
        def preorder(root,i,j,tree):
            if not root:
                return
            tree[i][j]=str(root.val)
            preorder(root.left,i+1,j-2**(height-i-1),tree)
            preorder(root.right,i+1,j+2**(height-i-1),tree)
        height=getheight(root)
        tree=[["" for _ in range(2**(height+1)-1)] for i in range(height+1)]
        preorder(root,0,(2**(height+1)-1-1)//2,tree)
        return tree