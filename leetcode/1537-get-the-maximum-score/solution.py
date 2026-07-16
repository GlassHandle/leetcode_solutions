class Solution:
    def maxSum(self, nums1: List[int], nums2: List[int]) -> int:
        @lru_cache(None)
        def helper(i,j,dir):
            if i==len(nums1) and dir==0:
                return 0
            if j==len(nums2) and dir==1:
                return 0
            else:
                if dir==1:
                    while i<len(nums1) and nums1[i]<nums2[j]:
                        i+=1
                    if i==len(nums1):
                        return sum(nums2[j:])
                    if i<len(nums1) and nums1[i]==nums2[j]:
                        return max(helper(i+1,j,0),helper(i,j+1,1))+nums2[j]
                    return helper(i,j+1,1)+nums2[j]
                else:
                    while j<len(nums2) and nums1[i]>nums2[j]:
                        j+=1
                    if j==len(nums2):
                        return sum(nums1[i:])
                    if j<len(nums2) and nums1[i]==nums2[j]:
                        return max(helper(i+1,j,0),helper(i,j+1,1))+nums1[i]
                    return helper(i+1,j,0)+nums1[i]
        return max(helper(0,0,0),helper(0,0,1))%(10**9+7)