class Solution:
    @lru_cache
    def integerReplacement(self, n: int) -> int:
        def repl(n,step):
            if n==1:
                return step
            elif n%2==0:
                return repl(n//2,step+1)
            else:
                return min(repl(n+1,step+1),repl(n-1,step+1))
        return repl(n,0)