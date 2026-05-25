class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        l=sorted(nums)
        for i in range(0,len(nums),3):
            if i==len(nums)-1 or i==len(nums)-2:
                return l[i]
            elif l[i]==l[i+1]==l[i+2]:
                pass
            else:
                return l[i]
            