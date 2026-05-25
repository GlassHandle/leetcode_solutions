from collections import Counter
class Solution:
    def findIntersectionValues(self, nums1: List[int], nums2: List[int]) -> List[int]:
        count1 = Counter(nums1)
        count2 = Counter(nums2)
        ans1 = sum(1 for x in nums1 if x in count2)
        ans2 = sum(1 for x in nums2 if x in count1)
        return [ans1, ans2]