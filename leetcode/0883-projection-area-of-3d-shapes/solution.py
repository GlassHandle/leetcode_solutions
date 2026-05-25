class Solution:
    def projectionArea(self, grid: List[List[int]]) -> int:
        ans=0
        for i in grid:
            m=0
            for j in i:
                if j!=0:
                    ans+=1
                    if j>m:
                        m=j
            ans+=m
        for i in range(len(grid[0])):
            m=0
            for j in range(len(grid)):
                if grid[j][i]>m:
                    m=grid[j][i]
            ans+=m
        return ans