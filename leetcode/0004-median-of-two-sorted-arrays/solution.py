class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        num=nums1+nums2
        l=len(num)
        num = sorted(num)
        
        if l%2==0:
            return ((num[int((l)/2)])+num[int((l-2)/2)])/2
        else:
            return num[int((l-1)/2)]