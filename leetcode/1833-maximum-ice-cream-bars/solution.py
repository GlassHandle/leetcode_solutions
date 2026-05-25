class Solution:
    def maxIceCream(self, costs: List[int], coins: int) -> int:
        a=max(costs)
        arr=[0]*(a+1)
        for i in costs:
            arr[i]+=1
        ans=0
        used=0
        for i in range(0,len(arr)):
            if used+arr[i]*i>=coins:
                return ans+(coins-used)//i
            ans+=arr[i]
            used+=arr[i]*i
        return ans