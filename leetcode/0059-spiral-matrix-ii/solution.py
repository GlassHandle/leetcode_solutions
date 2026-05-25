class Solution:
    def generateMatrix(self, n: int) -> List[List[int]]:
        a=[[0]*n for _ in range(n)]
        l=r=0
        u=d=n-1
        c=1
        while l<=d and r<=u:
            for i in range(r,u+1):a[l][i]=c;c+=1
            l+=1
            for i in range(l,d+1):a[i][u]=c;c+=1
            u-=1
            for i in range(u,r-1,-1):a[d][i]=c;c+=1
            d-=1
            for i in range(d,l-1,-1):a[i][r]=c;c+=1
            r+=1
        return a