class Solution:
    def findLHS(self, nums: List[int]) -> int:
        a=Counter(nums)
        m=0
        for i in a.keys():
            if a[i+1] != 0:
                m=max(m,a[i]+a[i+1])
        return m