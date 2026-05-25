class Solution:
    def minFallingPathSum(self, matrix: List[List[int]]) -> int:
        @lru_cache(None)
        def helper(i,j):
            if i==len(matrix):
                return 0
            ans=float('inf')
            for k in range(0,len(matrix)):
                if k!=j:
                    ans=min(ans,matrix[i][k]+helper(i+1,k))
            return ans
        return helper(0,-1)