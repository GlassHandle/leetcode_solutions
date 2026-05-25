# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> List[List[int]]:
        def path(root,s,t,ans,l):
            if not root:
                return
            s+=root.val
            ans.append(root.val)
            if root.left==None and root.right==None:
                print(s)
                if s==t:
                    l.append(ans[:])
                ans.pop()
                return
            path(root.left,s,t,ans,l)
            path(root.right,s,t,ans,l)
            ans.pop()
        l=[]
        path(root,0,targetSum,[],l)
        return l