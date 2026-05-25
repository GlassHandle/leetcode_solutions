class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        def helper(i,j,k):
            temp=board[i][j]
            board[i][j]='#'
            if k==len(word):
                return True
            a=False
            b=False
            c=False
            d=False
            if j!=len(board[0])-1 and board[i][j+1]==word[k]:
                a=helper(i,j+1,k+1)
            if j!=0 and board[i][j-1]==word[k]:
                b=helper(i,j-1,k+1)
            if i!=0 and board[i-1][j]==word[k]:
                c=helper(i-1,j,k+1)
            if i!=len(board)-1 and board[i+1][j]==word[k]:
                d=helper(i+1,j,k+1)
            board[i][j]=temp
            return a or b or c or d
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j]==word[0]:
                    if helper(i,j,1):
                        return True
        return False