# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def removeLeafNodes(self, root, target):
        def postorder(node, target):
            if not node:
                return None  
            node.left = postorder(node.left, target)
            node.right = postorder(node.right, target)
            if node.val == target and node.left is None and node.right is None:
                return None  
            return node  
        return postorder(root, target)