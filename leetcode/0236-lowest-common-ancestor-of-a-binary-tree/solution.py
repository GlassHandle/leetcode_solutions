# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def find(node,path):
            if not node:
                return
            if node==p or node==q:
                route.append(path)
            find(node.left,path+["l"])
            find(node.right,path+["r"])
        route=[]
        find(root,[])
        i=0
        while i<min(len(route[0]),len(route[1])) and route[0][i]==route[1][i]:
            if route[0][i]=="l":
                root=root.left
            else:
                root=root.right
            i+=1
        return root