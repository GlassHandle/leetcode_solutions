# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def createBinaryTree(self, descriptions: List[List[int]]) -> Optional[TreeNode]:
        def makehash():
            allnodes=set()
            a=defaultdict(list)
            for i in descriptions:
                a[i[0]].append(i[1:])
                allnodes.add(i[0])
                allnodes.add(i[1])
            for i in descriptions:
                allnodes.remove(i[1])
            return a,list(allnodes)[0]
        ans=[]
        m,root=makehash()
        rootNode=TreeNode(root)
        stack=[(root, rootNode)]
        while stack:
            stack2=[]
            for val,parent in stack:
                j=m[val]
                if not j:
                    left=None
                    right=None
                elif len(j)==1:
                    if j[0][1]==1:
                        left=j[0][0]
                        right=None
                    else:
                        left=None
                        right=j[0][0]
                else:
                    if j[0][1]==1:
                        left=j[0][0]
                        right=j[1][0]
                    else:
                        left=j[1][0]
                        right=j[0][0]
                if left is not None:
                    parent.left=TreeNode(left)
                    stack2.append((left,parent.left))
                if right is not None:
                    parent.right=TreeNode(right)
                    stack2.append((right,parent.right))
            stack=stack2
        return rootNode