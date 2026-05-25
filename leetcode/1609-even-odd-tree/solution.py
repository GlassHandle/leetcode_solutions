# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isEvenOddTree(self, root: Optional[TreeNode]) -> bool:
        def preorder(root,level):
            if not root:
                return True
            if len(levels)==level:
                levels.append([])
            if level%2==0 and len(levels[level]):
                if root.val<=levels[level][-1]:
                    return False
            if level%2==1 and len(levels[level]):
                if root.val>=levels[level][-1]:
                    return False
            levels[level].append(root.val)
            return root.val%2 != level%2 and preorder(root.left,level+1) and preorder(root.right,level+1)
        levels=[]
        a=preorder(root,0)
        return a