class Solution:
    def countDigitOne(self, n: int) -> int:
        @lru_cache(None)
        def helper(idx,tight,count):
            if idx==len(bound):
                return count
            ans=0
            ind=0
            if tight:
                ind=int(bound[idx])
            else:
                ind=9
            for j in dfs[:(ind+1)]:
                if j<int(bound[idx]):
                    if j==1:
                        ans+=helper(idx+1,0,count+1)
                    else:
                        ans+=helper(idx+1,0,count)
                if j==int(bound[idx]) and tight:
                    if j==1:
                        ans+=helper(idx+1,1,count+1)
                    else:
                        ans+=helper(idx+1,1,count)
                if j>=int(bound[idx]) and not tight:
                    if j==1:
                        ans+=helper(idx+1,0,count+1)
                    else:
                        ans+=helper(idx+1,0,count)
            return ans
        dfs=[0,1,2,3,4,5,6,7,8,9]
        bound=str(n)
        return helper(0,1,0)