class Solution:
    def onesMinusZeros(self, A: List[List[int]]) -> List[List[int]]:
        m = len(A)
        n = len(A[0])
        oneRow = [0] * m
        zeroRow = [0] * m
        oneCol = [0] * n
        zeroCol = [0] * n
        for i in range(m):
            for j in range(n):
                if A[i][j] == 1 :
                    oneRow[i] += 1
                    oneCol[j] += 1
                else :
                    zeroRow[i] += 1
                    zeroCol[j] += 1
        ans = [[0] * n for i in range(m)]
        for i in range(m):
            for j in range(n):
                ans[i][j] = oneRow[i] + oneCol[j] - zeroRow[i] - zeroCol[j]
        return ans