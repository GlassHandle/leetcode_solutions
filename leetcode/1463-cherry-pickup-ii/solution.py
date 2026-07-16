class Solution:
    def cherryPickup(self, grid: List[List[int]]) -> int:
        @lru_cache(None)
        def helper(row,robot1,robot2):
            if robot1<0 or robot2<0 or robot1==len(grid[0]) or robot2==len(grid[0]):
                return -float('inf')
            if row==len(grid):
                return 0
            ans=0
            for i in range(-1,2):
                for j in range(-1,2):
                    ans=max(helper(row+1,robot1+i,robot2+j),ans)
            if robot1==robot2:
                return ans+grid[row][robot1]
            else:
                return ans+grid[row][robot1]+grid[row][robot2]
        return helper(0,0,len(grid[0])-1)