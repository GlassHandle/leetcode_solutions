"""
# Definition for a Node.
class Node:
    def __init__(self, val: Optional[int] = None, children: Optional[List['Node']] = None):
        self.val = val
        self.children = children
"""

class Solution:
    def maxDepth(self, root: 'Node') -> int:
        def helper(root):
            if not root:
                return 0
            ans=1
            for i in root.children:
                ans=max(ans,helper(i)+1)
            return ans
        return helper(root)