class Solution:
    def uniquePathsIII(self, grid: List[List[int]]) -> int:
        total=0
        visited=[]
        start=[0,0]
        for i in range(0,len(grid)):
            for j in range(0,len(grid[0])):
                if grid[i][j]==1:
                    start=[i,j]
                    total+=1
                elif grid[i][j]==0:
                    total+=1
            visited.append([False]*len(grid[0]))
        def helper(i,j,done):
            if i<0 or j<0 or i>=len(grid) or j>=len(grid[0]):
                return
            if done==total:
                if grid[i][j]==2:
                    ans[0]+=1
                return
            visited[i][j]=True
            if i<len(grid)-1 and visited[i+1][j]!=True and grid[i+1][j]!=-1:
                helper(i+1,j,done+1)
            if i>0 and visited[i-1][j]!=True and grid[i-1][j]!=-1:
                helper(i-1,j,done+1)
            if j<len(grid[0])-1 and visited[i][j+1]!=True and grid[i][j+1]!=-1:
                helper(i,j+1,done+1)
            if j>0 and visited[i][j-1]!=True and grid[i][j-1]!=-1:
                helper(i,j-1,done+1)
            visited[i][j]=False
        ans=[0]
        helper(start[0],start[1],0)
        return ans[0]