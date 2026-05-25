class Solution:
    def kidsWithCandies(self, candies: List[int], extraCandies: int) -> List[bool]:
        x=max(candies)
        l=[]
        for i in candies:
            if i+extraCandies>=x:
                l.append(True)
            else:
                l.append(False)
        return l