class Solution:
    def countEven(self, num: int) -> int:
        def s(var):
            su=0
            while var>0:
                su+=var%10
                var//=10
            return su%2==0
        ans=0
        while num>0:
            if s(num):
                ans+=1
            num-=1
        return ans