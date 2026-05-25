class Solution:
    def largestAltitude(self, gain: List[int]) -> int:
        ma=gain[0]
        ans=0 if ma<0 else ma
        for i in gain[1:]:
            ma+=i
            if ma>ans:
                ans=ma
        return ans