class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        a=defaultdict(int)
        def helper(m,n):
            if m==1 or n==1:
                return 1
            elif (m,n) in a:
                return a[(m,n)]
            else:
                temp= helper(m-1,n)+helper(m,n-1)
                a[(m,n)]=temp
                a[(n,m)]=temp
                return temp
        return helper(m,n)