class Solution:
    def champagneTower(self, poured: int, query_row: int, query_glass: int) -> float:
         tower = [[0.0] * (r + 1) for r in range(101)]
         tower[0][0]=poured
         for i in range(100):
            for j in range(len(tower[i])):
                if tower[i][j]>=1:
                    tower[i+1][j]+=(tower[i][j]-1)/2
                    tower[i+1][j+1]+=(tower[i][j]-1)/2
                if i==query_row and j==query_glass:
                    return 1 if tower[i][j]>=1 else tower[i][j]