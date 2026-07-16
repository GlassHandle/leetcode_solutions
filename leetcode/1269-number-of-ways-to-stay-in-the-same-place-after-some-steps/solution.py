class Solution:
    def numWays(self, steps: int, arrLen: int) -> int:
        @lru_cache(None)
        def helper(i,step):
            if step==0:
                if i==0:
                    return 1
                else:
                    return 0
            if i==arrLen or i==-1:
                return 0
            else:
                return (helper(i+1,step-1)+helper(i-1,step-1)+helper(i,step-1))%(10**9+7)
        return helper(0,steps)