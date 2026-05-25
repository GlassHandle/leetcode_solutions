class Solution:
    def minimumTotal(self, triangle: List[List[int]]) -> int:
        @lru_cache(maxsize=None)
        def mi(i,j):
            if i==len(triangle):
                return 0
            return triangle[i][j]+min(mi(i+1,j),mi(i+1,j+1))
        return mi(0,0)