class Solution:
    def uniquePaths(self, grid: List[List[int]]) -> int:
        @lru_cache(None)
        def paths(i,j):
            if i==len(grid)-1 and j==len(grid[0])-1:
                return 1
            elif i>=len(grid) or j>=len(grid[0]):
                return 0
            if j<len(grid[0])-1 and grid[i][j+1]==1:
                direc=0
                temp1=i
                temp2=j+1
                while temp1<len(grid) and temp2<len(grid[0]) and grid[temp1][temp2]==1:
                    if direc==1:
                        temp2+=1
                        direc=0
                    else:
                        temp1+=1
                        direc=1
                a=paths(temp1,temp2)
            else:
                a=paths(i,j+1)
            if i<len(grid)-1 and grid[i+1][j]==1:
                direc=1
                temp1=i+1
                temp2=j
                while temp1<len(grid) and temp2<len(grid[0]) and grid[temp1][temp2]==1:
                    if direc==1:
                        temp2+=1
                        direc=0
                    else:
                        temp1+=1
                        direc=1
                b=paths(temp1,temp2)
            else:
                b=paths(i+1,j)
            return a+b
        return paths(0,0)%(10**9 + 7)