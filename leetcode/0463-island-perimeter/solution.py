class Solution:
    def islandPerimeter(self, grid: List[List[int]]) -> int:
        def helper(i,j):
            if i<0 or i>=len(grid) or j<0 or j>=len(grid[0]) or grid[i][j]==0:
                return False
            if (i,j) in visited:
                return True
            visited.add((i,j))
            if not helper(i+1,j):
                ans[0]+=1
            if not helper(i-1,j):
                ans[0]+=1
            if not helper(i,j-1):
                ans[0]+=1
            if not helper(i,j+1):
                ans[0]+=1
            return True
        ans=[0]
        visited=set()
        for i in range(0,len(grid)):
            t=False
            for j in range(len(grid[0])):
                if grid[i][j]==1:
                    t=True
                    helper(i,j)
                    return ans[0]
        return 0