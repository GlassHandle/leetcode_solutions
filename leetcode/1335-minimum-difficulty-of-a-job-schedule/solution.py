class Solution:
    def minDifficulty(self, A:List[int], d:int) -> int:
        @lru_cache(None)
        def dfs(i,d):
            if d==1:
                return max(A[i:])
            ans,maxi=float('inf'),0
            for j in range(i,n-d+1):
                maxi=max(maxi,A[j])
                ans=min(ans,maxi+dfs(j+1,d-1))
            return ans
        n=len(A)
        if n<d:
            return -1
        return dfs(0,d)