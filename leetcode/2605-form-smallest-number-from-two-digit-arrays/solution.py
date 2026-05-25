class Solution:
    def minNumber(self, nums1: List[int], nums2: List[int]) -> int:
        nums1=set(nums1)
        nums2=set(nums2)
        nums3=nums1.intersection(nums2)
        if len(nums3)>0:
            return min(nums3)
        a=min(nums1)
        b=min(nums2)
        return min(a,b)*10+max(a,b)