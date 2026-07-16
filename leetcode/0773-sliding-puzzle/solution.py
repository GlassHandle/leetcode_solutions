class Solution:
    def slidingPuzzle(self, board: List[List[int]]) -> int:
        solved=((1,2,3),(4,5,0))
        for i in range(2):
            for j in range(3):
                if board[i][j]==0:
                    x,y=i,j
        start=tuple(map(tuple,board))
        q=deque([(start,x,y,0)])
        visited={start}
        while q:
            state,i,j,moves=q.popleft()
            if state==solved:
                return moves
            board = [list(row) for row in state]
            for l,m in ((1,0),(-1,0),(0,1),(0,-1)):
                x,y=i+l,j+m
                if 0<=x<2 and 0<=y<3:
                    board[i][j],board[x][y]=board[x][y],board[i][j]
                    new_state=tuple(map(tuple,board))
                    if new_state not in visited:
                        visited.add(new_state)
                        q.append((new_state,x,y,moves+1))
                    board[i][j],board[x][y]=board[x][y],board[i][j]
        return -1