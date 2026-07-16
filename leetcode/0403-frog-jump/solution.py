class Solution:
    def canCross(self, stones: List[int]) -> bool:
        @lru_cache(None)
        def helper(i,dist):
            if i==len(stones)-1:
                return True
            j=0
            for j in range(i+1,len(stones)):
                if dist-2<stones[j]-stones[i]<dist+2:
                    if helper(j,stones[j]-stones[i]):
                        return True
            if j==len(stones):
                return False
            return False
        return helper(0,0)