class Solution:
    def transformArray(self, nums: List[int]) -> List[int]:
        o=0
        e=0
        for i in nums:
            if i%2==0:
                e+=1
            else:
                o+=1
        return [0]*e + [1]*o