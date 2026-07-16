# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution(object):
    def generateTrees(self, n):
        def helper(arr):
            if len(arr)==0:
                return [None]
            else:
                all_trees=[]
                for i in range(len(arr)):
                    left=helper(arr[0:i])
                    right=helper(arr[i+1:])
                    for a in left:
                        for b in right: 
                            node=TreeNode(arr[i])
                            node.left=a
                            node.right=b
                            all_trees.append(node)
                return all_trees
        ans=[]
        arr=[]
        i=1
        while i<=n:
            arr.append(i)
            i+=1
        return helper(arr)