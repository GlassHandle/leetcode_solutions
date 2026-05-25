from collections import Counter
class Solution:
    def intersect(self, nums1: List[int], nums2: List[int]) -> List[int]:
        s=list(set(nums1)&set(nums2))
        nums1=Counter(nums1)
        nums2=Counter(nums2)
        ans=[]
        for i in s:
            ans+=([i]*min(nums1[i],nums2[i]))
        return ans