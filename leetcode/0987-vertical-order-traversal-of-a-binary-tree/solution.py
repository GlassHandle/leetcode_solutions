# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import defaultdict
class Solution:
    def verticalTraversal(self, root: Optional[TreeNode]) -> List[List[int]]:
        def preorder(root, x, y, nodes):
            if not root:
                return
            nodes.append((x, y, root.val))
            preorder(root.left, x - 1, y + 1, nodes)
            preorder(root.right, x + 1, y + 1, nodes)
        nodes = []
        preorder(root, 0, 0, nodes)
        nodes.sort()
        ans = defaultdict(list)
        for x, y, val in nodes:
            ans[x].append(val)
        return [ans[i] for i in sorted(ans)]