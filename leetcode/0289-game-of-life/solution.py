class Solution:
    def gameOfLife(self, board: List[List[int]]) -> None:
        def helper(i,j):
            if i==len(board) and j==0:
                return
            curr_val=board[i][j]
            neighbour=0
            neighbour+=1 if i>0 and j>0 and board[i-1][j-1] else 0
            neighbour+=1 if i>0 and board[i-1][j] else 0
            neighbour+=1 if i>0 and j<len(board[0])-1 and board[i-1][j+1] else 0
            neighbour+=1 if j>0 and board[i][j-1] else 0
            neighbour+=1 if j<len(board[0])-1 and board[i][j+1] else 0
            neighbour+=1 if i<len(board)-1 and j>0 and board[i+1][j-1] else 0
            neighbour+=1 if i<len(board)-1 and board[i+1][j] else 0
            neighbour+=1 if i<len(board)-1 and j<len(board[0])-1 and board[i+1][j+1] else 0
            if j==len(board[0])-1:
                helper(i+1,0)
            else:
                helper(i,j+1)
            if curr_val==1 and neighbour<2:
                board[i][j]=0
            elif curr_val==1 and (neighbour==2 or neighbour==3): 
                board[i][j]=1
            elif curr_val==1 and neighbour>=4:
                board[i][j]=0
            elif curr_val==0 and neighbour==3:
                board[i][j]=1
            return
        helper(0,0)