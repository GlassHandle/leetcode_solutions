# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isCompleteTree(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        isnullvisited=False
        stack=[root]
        while stack:
            stack2=[]
            for i in stack:
                if i.left:
                    if isnullvisited:
                        return False
                    stack2.append(i.left)
                else:
                    isnullvisited=True
                if i.right:
                    if isnullvisited:
                        return False
                    stack2.append(i.right)
                else:
                    isnullvisited=True
            stack=stack2
        return True