class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        @lru_cache(None)
        def helper(i,j):
            a=0
            if i!=0 and matrix[i-1][j]<matrix[i][j]:
                a=helper(i-1,j)
            b=0
            if i!=len(matrix)-1 and matrix[i+1][j]<matrix[i][j]:
                b=helper(i+1,j)
            c=0
            if j!=0 and matrix[i][j-1]<matrix[i][j]:
                c=helper(i,j-1)
            d=0
            if j!=len(matrix[0])-1 and matrix[i][j+1]<matrix[i][j]:
                d=helper(i,j+1)
            return max(a,b,c,d)+1
        rows,cols=len(matrix),len(matrix[0])
        return max(helper(i,j) for i in range(rows) for j in range(cols))