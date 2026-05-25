class Solution:
    def countNegatives(self, grid: List[List[int]]) -> int:
        l=0
        for i in range(0,len(grid)):
            for j in range(0,len(grid[0])):
                if grid[i][j]<0:
                    l+=len(grid[0])-j
                    break
        return l