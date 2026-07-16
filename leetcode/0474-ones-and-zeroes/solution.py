class Solution:
    def findMaxForm(self, strs: List[str], m: int, n: int) -> int:
        @lru_cache(None)
        def helper(i,num_one,num_zero):
            if num_one<0 or num_zero<0:
                return -1
            if i==len(strs):
                return 0
            a=helper(i+1,num_one,num_zero)
            for j in strs[i]:
                if j=="1":
                    num_one-=1
                else:
                    num_zero-=1
            b=1+helper(i+1,num_one,num_zero)
            return max(a,b)
        return helper(0,n,m)