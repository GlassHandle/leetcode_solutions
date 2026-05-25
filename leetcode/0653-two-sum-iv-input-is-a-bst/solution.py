# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findTarget(self, root: Optional[TreeNode], k: int) -> bool:
        def bfs(root):
            if not root:
                return False
            if k-root.val in a:
                return True
            a.add(root.val)
            return bfs(root.right) or bfs(root.left)
        a=set()
        return bfs(root)
        