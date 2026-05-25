class Solution:
    def numRookCaptures(self, board: List[List[str]]) -> int:
        l=0
        for i in range(0,len(board)):
            if "R" in board[i]:
                r=board[i].index("R")
                for j in range(r-1,-1,-1):
                    if board[i][j]!="." :
                        if board[i][j]=="p":
                            l+=1
                        break
                for j in range(r+1,len(board[i])):
                    if board[i][j]!=".":
                        if board[i][j]=="p":
                            l+=1
                        break
                for j in range(i-1,-1,-1):
                    if board[j][r]!=".":
                        if board[j][r]=="p":
                            l+=1
                        break
                for j in range(i+1,8):
                    if board[j][r]!=".":
                        if board[j][r]=="p":
                            l+=1
                        break
                break
        return l