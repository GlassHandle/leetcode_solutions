class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        c=0
        for i in range(len(nums)):
            if val==nums[i]:
                c+=1
        for i in range(c):
            nums.remove(val)
            nums.append("")
        b=len(nums)-c
        return b