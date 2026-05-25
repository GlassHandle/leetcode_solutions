# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        def inorder(root,l,i):
            if not root:
                l.append(i)
                return
            i+=1
            inorder(root.left,l,i)
            inorder(root.right,l,i)
        def inorde(root,l,i):
            if not root:
                return
            l[i].append(root.val)
            inorde(root.left,l,i+1)
            inorde(root.right,l,i+1)
        l=[]
        inorder(root,l,0)
        c=max(l)
        l=[]
        for i in range(c):
            l.append([])
        print(l)
        inorde(root,l,0)
        for i in range(1,len(l),2):
            l[i]=l[i][::-1]
        return l