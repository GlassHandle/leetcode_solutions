class Solution:
    def findNumbers(self, nums: List[int]) -> int:
        ans=0
        for i in nums:
            if 10<=i<100 or 1000<=i<10000 or i==100000:
                ans+=1
        return ans