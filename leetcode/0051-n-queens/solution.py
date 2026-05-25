class Solution(object):
    def solveNQueens(self, n):
        def place(n,i,board,ans):
            if i==n:
                ans.append(["".join(row) for row in board])
                return
            for j in range(n):
                board[i][j]="Q"
                if safe(n,board,i,j):
                    place(n,i+1,board,ans)
                board[i][j]="."
        def safe(n,board,i,j):
            for k in range(n):
                if k!=i and board[k][j]=="Q":
                    return False
            x,y =i-1,j-1
            while x >= 0 and y >= 0:
                if board[x][y] == "Q":
                    return False
                x-=1
                y-=1
            x,y= i-1, j+1
            while x >= 0 and y < n:
                if board[x][y] == "Q":
                    return False
                x-=1
                y+=1
            return True
        ans=[]
        board = [["."] * n for _ in range(n)]
        place(n,0,board,ans)
        return ans