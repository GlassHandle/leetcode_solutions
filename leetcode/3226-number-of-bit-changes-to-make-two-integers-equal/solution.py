class Solution:
    def minChanges(self, n: int, k: int) -> int:
        if n==k:
            return 0
        a=bin(n)[2:]
        b=bin(k)[2:]
        l=len(a)
        m=len(b)
        if l>m:
            b='0'*(l-m)+b
        if m>l:
            a='0'*(m-l)+a
        n=0
        for i in range(0,l):
            print(i)
            if a[i]==b[i]:
                pass
            elif a[i]=='1' and b[i]=='0':
                n+=1
            else:
                return -1
        return n