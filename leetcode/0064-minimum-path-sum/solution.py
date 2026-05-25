class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        @lru_cache(None)
        def helper(i,j):
            if i==len(grid)-1 and j==len(grid[0])-1:
                return grid[-1][-1]
            elif i>=len(grid) or j>=len(grid[0]):
                return float('inf')
            else:
                return min(helper(i+1,j),helper(i,j+1))+grid[i][j]
        return helper(0,0)