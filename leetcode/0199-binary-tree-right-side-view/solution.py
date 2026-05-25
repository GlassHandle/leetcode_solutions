# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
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
        ans=[]
        for i in levels:
            ans.append(i[-1])
        return ans