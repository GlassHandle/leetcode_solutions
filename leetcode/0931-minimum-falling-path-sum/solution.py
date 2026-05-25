class Solution:
    def minFallingPathSum(self, matrix: List[List[int]]) -> int:
        @lru_cache(None)
        def helper(i,j):
            if j<0 or j>=len(matrix):
                return float('inf')
            if i==len(matrix):
                return 0
            return min(helper(i+1,j),helper(i+1,j+1),helper(i+1,j-1))+matrix[i][j]
        def start():
            ans=float('inf')
            for i in range(0,len(matrix)):
                ans=min(helper(0,i),ans)
            return ans
        return start()