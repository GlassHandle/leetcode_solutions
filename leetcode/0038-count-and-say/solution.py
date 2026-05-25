class Solution:
    def countAndSay(self, n: int) -> str:
        if n==1:
            return "1"
        else:
            a=self.countAndSay(n-1)
            ans=""
            b=1
            for i in range(1,len(a)):
                if a[i]==a[i-1]:
                    b+=1
                else:
                    ans+=(str(b)+a[i-1])
                    b=1
            ans+=str(b)+a[-1]
            return ans