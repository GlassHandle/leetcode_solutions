class Solution:
    def nextGreaterElement(self, nums1: List[int], nums2: List[int]) -> List[int]:
        n=[]
        for i in nums1:
            i=nums2.index(i)
            m=-1
            l=nums2[i]
            for j in range(i+1,len(nums2)):
                if l<nums2[j]:
                    m=nums2[j]
                    break
            n.append(m)
        return n