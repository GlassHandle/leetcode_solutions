class Solution:
    def findTheDistanceValue(self, arr1: List[int], arr2: List[int], d: int) -> int:
        ans=0
        for i in arr1:
            t=True
            for j in arr2:
                if abs(i-j)<=d:
                    t=False
                    break
            if t==True:
                ans+=1
        return ans