class Solution:
    def reverseOddLevels(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        def inorde(left, right, i):
            if not left or not right:
                return
            if i % 2 == 1:
                left.val, right.val = right.val, left.val 
            inorde(left.left, right.right, i + 1)
            inorde(left.right, right.left, i + 1)
        
        if root:
            inorde(root.left, root.right, 1)
        return root