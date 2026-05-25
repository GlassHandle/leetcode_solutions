class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        if target not in nums:
            return [-1,-1]
        l=[]
        l.append(nums.index(target))
        l.append(len(nums)-nums[::-1].index(target)-1)
        return l