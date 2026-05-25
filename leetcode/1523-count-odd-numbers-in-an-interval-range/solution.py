class Solution:
    def countOdds(self, low: int, high: int) -> int:
        count=0
        count+=1 if low%2==1 else 0
        count+=1 if high%2==1 else 0
        if count==2:
            return count+(high-low)//2 -1
        else:
            return count+(high-low)//2 