class Trie:
    def __init__(self):
        self.childrens={}
        self.comp=False
    def addWord(self,word):
        curr=self
        for i in word:
            if i not in curr.childrens:
                curr.childrens[i]=Trie()
            curr=curr.childrens[i]
        curr.comp=True
class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        def helper(i,j,node,word):
            if i<0 or i>=len(board) or j<0 or j>=len(board[0]):
                return 
            if (i,j) in visited:
                return 
            visited.add((i,j))
            if node.comp==True:
                ans.append(word)
                node.comp=False
            for di, dj in dirs:
                ni=i+di
                nj=j+dj
                if ni>=0 and ni<len(board) and nj>=0 and nj<len(board[0]):
                    if board[ni][nj] in node.childrens:
                        helper(ni,nj,node.childrens[board[ni][nj]],word+board[ni][nj])
            visited.remove((i,j))
            return
        root=Trie()
        for i in words:
            root.addWord(i)
        ans=[]
        visited=set()
        dirs=[(-1,0),(1,0),(0,-1),(0,1)]
        for i in range(0,len(board)):
            for j in range(0,len(board[0])):
                if board[i][j] in root.childrens:
                    helper(i,j,root.childrens[board[i][j]],board[i][j])
        return ans