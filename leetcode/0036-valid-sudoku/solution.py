class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row = [set() for _ in range(9)]
        col = [set() for _ in range(9)]
        box = [set() for _ in range(9)]
        
        for i in range(9):
            for j in range(9):
                x = board[i][j]
                if x == '.': continue
                b = (i // 3) * 3 + (j // 3)
                if x in row[i] or x in col[j] or x in box[b]:
                    return False
                row[i].add(x)
                col[j].add(x)
                box[b].add(x)
        return True