class Solution:
    def nearestPalindromic(self, n: str) -> str:
        def make(p,k):
            s=str(p)
            if k%2:
                return int(s+s[:-1][::-1])
            else:
                return int(s+s[::-1])
        ans=[]
        k=len(n)
        p=int(n[:(k+1)//2])
        ans.append(make(p,k))
        ans.append(make(p+1,k))
        ans.append(make(p-1,k))
        ans.append(pow(10,k)+1)
        ans.append(pow(10,k-1)-1)
        # print(ans)
        temp=float('inf')
        diff=float('inf')
        for i in ans:
            if int(i)==int(n):
                continue
            if abs(int(n)-int(i))<diff:
                temp=int(i)
                diff=abs(int(n)-int(i))
            elif abs(int(n)-int(i))==diff:
                temp=min(int(i),temp)
        return str(temp)