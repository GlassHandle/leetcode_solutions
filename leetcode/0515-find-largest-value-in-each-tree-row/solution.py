# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def largestValues(self, root: Optional[TreeNode]) -> List[int]:
        def helper(root,depth):
            if not root:
                return
            if depth==len(ans):
                ans.append(root.val)
            elif ans[depth]<root.val:
                ans[depth]=root.val
            helper(root.left,depth+1)
            helper(root.right,depth+1)
        if not root:
            return []
        ans=[root.val]
        helper(root,0)
        return ans