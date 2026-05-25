class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        def helper(i,j):
            if i==len(matrix):
                return
            temp=matrix[i][j]
            if j<len(matrix[0])-1:
                helper(i,j+1)
            else:
                helper(i+1,0)
            if temp==0:
                for k in range(len(matrix[0])):
                    matrix[i][k]=0
                for k in range(len(matrix)):
                    matrix[k][j]=0
        helper(0,0)