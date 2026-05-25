class Solution:
    def targetIndices(self, nums: List[int], target: int) -> List[int]:
        less=0
        eq=0
        for i in nums:
            if i<target:
                less+=1
            elif i==target:
                eq+=1
        ans=[]
        for i in range(less,less+eq):
            ans.append(i)
        return ans