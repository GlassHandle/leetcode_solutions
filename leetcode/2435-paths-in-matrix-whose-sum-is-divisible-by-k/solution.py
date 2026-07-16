class Solution:
    def numberOfPaths(self, grid: List[List[int]], k: int) -> int:
        dp={}
        def helper(i,j,curr):
            key=f"${i},${j},${curr}"
            if key in dp:
                return dp[key]
            curr=(curr+grid[i][j])%k
            if i==len(grid)-1 and j==len(grid[0])-1:
                if (curr)==0:
                    return 1
                else:
                    return 0
            ans=0
            if i!=len(grid)-1:
                ans+=(helper(i+1,j,curr))%(10**9+7)
            if j!=len(grid[0])-1:
                ans+=(helper(i,j+1,curr))%(10**9+7)
            dp[key]=ans
            return ans%(10**9+7)
        return helper(0,0,0)