class Solution:
    def calculateMinimumHP(self, dungeon: List[List[int]]) -> int:
        @lru_cache(None)
        def helper(i,j):
            if i==len(dungeon)-1 and j==len(dungeon[0])-1:
                return max(1,1-dungeon[i][j])
            if i<len(dungeon)-1:
                down=helper(i+1,j)
            else:
                down=float('inf')
            if j<len(dungeon[0])-1:
                right=helper(i,j+1)
            else:
                right=float('inf')
            return max(1,min(down,right)-dungeon[i][j])
        return helper(0,0)