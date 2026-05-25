class Solution:
    def maxDivScore(self, nums: List[int], divisors: List[int]) -> int:
        ans=divisors[0]
        m=0
        for i in range(0,len(divisors)):
            n=0
            for j in range(0,len(nums)):
                if nums[j]%divisors[i]==0:
                    n+=1
            if n>m:
                m=n
                ans=divisors[i]
            if n==m:
                if ans>divisors[i]:
                    ans=divisors[i]
        return ans