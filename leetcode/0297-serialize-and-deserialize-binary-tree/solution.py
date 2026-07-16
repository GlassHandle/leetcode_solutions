# Definition for a binary tree node.
# class TreeNode(object):
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Codec:

    def serialize(self, root):
        def inorder(root):
            if not root:
                return " N"
            ans=inorder(root.left)
            ans+=inorder(root.right)
            return " "+str(root.val)+ans
        ans=inorder(root)
        print(ans)
        return ans.strip()
    def deserialize(self, data):
        self.i=0
        def inorder(data,index,root):
            if data[index]=="N":
                self.i+=1
                return None
            root=TreeNode(data[self.i])
            self.i+=1
            root.left=inorder(data,self.i,root.left)
            root.right=inorder(data,self.i,root.right)
            return root
        data=data.split(" ")
        if not data:
            return None
        return inorder(data,0,None)

# Your Codec object will be instantiated and called as such:
# ser = Codec()
# deser = Codec()
# ans = deser.deserialize(ser.serialize(root))