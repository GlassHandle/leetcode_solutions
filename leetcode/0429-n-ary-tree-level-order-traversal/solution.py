"""
# Definition for a Node.
class Node:
    def __init__(self, val: Optional[int] = None, children: Optional[List['Node']] = None):
        self.val = val
        self.children = children if children is not None else []
"""

class Solution:
    def levelOrder(self, root: 'Node') -> List[List[int]]:
        def inorder(root, l, depth):
            if not root:
                return
            if len(l) <= depth:
                l.append([])  
            l[depth].append(root.val)
            for child in root.children:
                inorder(child, l, depth + 1)   
        l = []
        inorder(root, l, 0)
        return l