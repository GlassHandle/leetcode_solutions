class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        def helper(assume):
            stack=[]
            for i in nums:
                if stack and stack[-1]+i<=assume:
                    stack[-1]+=i
                else:
                    stack.append(i)
            if len(stack)<=k:
                return True
            return False
        a=max(nums)
        b=sum(nums)
        ans=0
        while a<=b:
            mid=a+(b-a)//2
            if helper(mid):
                ans=mid
                b=mid-1
            else:
                a=mid+1
        return ans