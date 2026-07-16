class Solution:
    def numOfWays(self, n: int) -> int:
        start_3=6
        start_2=6
        ans=12
        for i in range(2,n+1):
            temp2=start_3*2
            temp3=start_3*2
            temp3+=start_2*2
            temp2+=start_2*3
            ans=temp2+temp3
            start_3=temp3
            start_2=temp2
        return ans%(10**9+7)