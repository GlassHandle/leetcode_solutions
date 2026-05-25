from itertools import combinations
class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        nums=[1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20]
        nums=nums[0:n]
        return list(combinations(list(nums),k))