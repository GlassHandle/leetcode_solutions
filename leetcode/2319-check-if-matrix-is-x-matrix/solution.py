class Solution:
    def checkXMatrix(self, grid: List[List[int]]) -> bool:
        x=0
        y=len(grid)-1
        for i in range(0,len(grid)):
            for j in range(0,len(grid)):
                if (j==x or j==y) and grid[i][j]==0:
                    return False
                elif (j!=x and j!=y) and grid[i][j]!=0:
                    return False
            x+=1
            y-=1
        return True