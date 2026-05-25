class Solution:
    def countIslands(self, grid: List[List[int]], k: int) -> int:
        def dfs(grid,i,j):
            if i<0 or j<0 or i>=len(grid) or j>=len(grid[0]):
                return 0
            if grid[i][j]==0:
                return 0
            val=grid[i][j]
            grid[i][j]=0
            return dfs(grid,i+1,j)+dfs(grid,i-1,j)+dfs(grid,i,j+1)+dfs(grid,i,j-1)+val
        ans=0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]!=0:
                    g=dfs(grid,i,j)
                    ans+=1 if g%k==0 else 0
        return ans