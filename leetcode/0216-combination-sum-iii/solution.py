class Solution:
    def combinationSum3(self, k: int, n: int) -> List[List[int]]:
        def ans(l,sum,i,p,n,k):
            if i==10:
                if sum==n and len(p)==k:
                    l.append(p)
                return
            x=p[:]
            ans(l,sum,i+1,x,n,k)
            sum+=i
            x=p[:]+[i]
            ans(l,sum,i+1,x,n,k)
        l=[]
        ans(l,0,1,[],n,k)
        return l