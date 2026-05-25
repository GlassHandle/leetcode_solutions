class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        b=sorted(list(set(nums)))
        for i in range(0,len(nums)):
            nums.pop()
        for i in range(0,len(b)):
            nums.append(b[i])
        return len(nums)