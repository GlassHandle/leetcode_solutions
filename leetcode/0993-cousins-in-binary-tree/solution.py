class Solution:
    def isCousins(self, root: Optional[TreeNode], x: int, y: int) -> bool:
        def inorder(root, result, depth, parent):
            if not root:
                return
            if root.val == x or root.val == y:
                result.append((depth, parent))  
            inorder(root.left, result, depth + 1, root.val)
            inorder(root.right, result, depth + 1, root.val)
        
        result = []
        inorder(root, result, 0, None)
        
        return len(result) == 2 and result[0][0] == result[1][0] and result[0][1] != result[1][1]
