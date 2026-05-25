class Solution:
    def search(self, nums: List[int], target: int) -> int:
        a=-1
        b=len(nums)
        while b-a>1:
            mid = a+ (b-a)//2
            if nums[mid]<target:
                a=mid
            elif nums[mid]>target:
                b=mid
            else:
                return mid
        return -1
        