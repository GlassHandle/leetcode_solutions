from collections import Counter
class Solution:
    def canMakeSquare(self, grid: List[List[str]]) -> bool:
        squares = [
            [grid[0][0], grid[0][1], grid[1][0], grid[1][1]],
            [grid[0][1], grid[0][2], grid[1][1], grid[1][2]],
            [grid[1][0] ,grid[1][1], grid[2][0], grid[2][1]],
            [grid[1][1] ,grid[1][2], grid[2][1], grid[2][2]],
            ]
        for i in squares:
            c=Counter(i).values()
            if  3 in c or 4 in c:
                return True
        return False