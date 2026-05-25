# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def binaryTreePaths(self, root: Optional[TreeNode]) -> List[str]:
        def inorder(root,ans,s):
            if not root:
                return
            if not root.right and not root.left:
                ans.append(s+str(root.val))
            s+=str(root.val)+"->"
            inorder(root.left,ans,s[:])
            inorder(root.right,ans,s[:])
        ans=[]
        inorder(root,ans,"")
        return ans