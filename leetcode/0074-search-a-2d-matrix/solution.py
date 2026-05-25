class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        for i in range(0,len(matrix)):
            if matrix[i][-1]>=target:
                if target in matrix[i]:
                    return True
                return False
        return False