# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxSumBST(self, root: Optional[TreeNode]) -> int:
        def helper(root):
            if not root:
                return 0,True,float("inf"),-float('inf')
            sum_l,is_bst1,mini1,maxi1=helper(root.left)
            sum_r,is_bst2,mini2,maxi2=helper(root.right)
            if maxi1>root.val:
                return 0,False,0,0
            if mini2<root.val:
                return 0,False,0,0
            if is_bst1 and is_bst2:
                is_bst=True
                if root.left:
                    is_bst=(root.val>root.left.val) and True
                if root.right:
                    is_bst=(root.val<root.right.val) and is_bst
                if is_bst:
                    summ=sum_l+sum_r+root.val
                    ans[0]=max(ans[0],summ)
                    mini1=min(root.val,mini1)
                    maxi2=max(root.val,maxi2)
                    return summ,True,mini1,maxi2
                else:
                    return 0,False,0,0
            return 0,False,0,0
        ans=[0]
        helper(root)
        return ans[0]