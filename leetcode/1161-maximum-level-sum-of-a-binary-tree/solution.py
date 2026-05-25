# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxLevelSum(self, root: Optional[TreeNode]) -> int:
        def inorder(root, levels, depth):
            if not root:
                return
            if len(levels) <= depth:
                levels.append([]) 
            levels[depth].append(root.val)
            inorder(root.left, levels, depth + 1)   
            inorder(root.right, levels, depth + 1)  
        levels = []
        inorder(root, levels, 0)
        x=sum(levels[0])
        ans=0
        for i in range(1,len(levels)):
            l=x
            x=max(sum(levels[i]),x)
            if l!=x:
                ans=i
        return ans+1