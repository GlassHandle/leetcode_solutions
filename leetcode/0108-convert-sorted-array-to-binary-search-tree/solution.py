# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        def split(arr):
            if len(arr)==0:
                return None
            root=TreeNode(arr[len(arr)//2])
            root.left=split(arr[:len(arr)//2])
            root.right=split(arr[len(arr)//2+1:])
            return root
        return split(nums)